# -*- coding: utf-8 -*-
"""Copy features from one layer to another with a field mapping."""

import html
from collections import Counter

from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QBrush, QColor, QFont, QPalette
from qgis.PyQt.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)
from qgis.core import QgsApplication, QgsProject, QgsVectorLayer, QgsWkbTypes

from .buttons import ask, make_menu_action as build_menu_action, make_toolbar_button, report
from .field_map_clip import (
    ask_clipboard_crs,
    build_clipboard_layer,
    prepare_clipboard_features,
    read_clipboard_text,
)
from .field_map_core import (
    auto_match_target_to_source,
    field_fill_stats,
    field_type_label,
    geometry_family,
    geometry_types_compatible,
    transfer_features,
)
from .field_map_file import load_vector_layer, open_filter, query_file_sublayers, sublayer_label
from .i18n import apply_direction, subscribe, tr
from .qt_compat import accepted, enum_int, qt_attr, run_dialog, user_role

_BUTTON = "lpt:field_map"
_GROUP_NAME = "字段映射"
_GROUP_PROP = "lpt_field_map_group"
_LOADED_PROP = "lpt_field_map_loaded"
_SKIP = "（不映射）"
_MEMORY = {}
_FILE_IDS = []
_LOADED_IDS = set()
_DIALOG = None
_DUP_STYLE = (
    "QComboBox { background: #ffebee; color: #c62828; font-weight: bold;"
    " border: 1px solid #e57373; }"
)
_RED = QColor("#c62828")
_GREEN = QColor("#2e7d32")


def _icon():
    try:
        icon = QgsApplication.getThemeIcon("/mActionEditCopy.svg")
        if icon is not None and not icon.isNull():
            return icon
    except Exception:
        pass  # nosec
    try:
        icon = QgsApplication.getThemeIcon("/mActionDuplicateLayer.svg")
        if icon is not None and not icon.isNull():
            return icon
    except Exception:
        pass  # nosec
    from .icons import load_icon

    return load_icon("style")


def _text_color(widget):
    palette = widget.palette()
    role = getattr(QPalette, "Text", None)
    if role is None:
        nested = getattr(QPalette, "ColorRole", None)
        role = getattr(nested, "Text", None) if nested is not None else None
    if role is None:
        return QColor("#202020")
    try:
        return palette.color(role)
    except Exception:
        return QColor("#202020")


def make_action(iface):
    tr("字段映射复制")
    tr("字段映射")
    tr("（不映射）")
    tr("按字段对照，把源图层的要素复制到目标图层。可从文件或剪贴板加载源图层。这次的对照会记住，关掉 QGIS 后清空。")
    return make_toolbar_button(
        iface,
        _BUTTON,
        "LayersPanelToolsFieldMap",
        "字段映射复制",
        "按字段对照，把源图层的要素复制到目标图层。可从文件或剪贴板加载源图层。这次的对照会记住，关掉 QGIS 后清空。",
        _icon(),
        lambda: open_field_map(iface),
    )


def make_menu_action(iface):
    return build_menu_action(
        iface,
        "LayersPanelToolsFieldMapMenu",
        "字段映射复制",
        "按字段对照，把源图层的要素复制到目标图层。可从文件或剪贴板加载源图层。这次的对照会记住，关掉 QGIS 后清空。",
        _icon(),
        lambda: open_field_map(iface),
    )


def close_field_map():
    global _DIALOG
    dialog = _DIALOG
    _DIALOG = None
    if dialog is not None:
        try:
            dialog.close()
        except RuntimeError:
            pass  # nosec


def open_field_map(iface):
    global _DIALOG
    parent = None
    try:
        parent = iface.mainWindow()
    except Exception:
        parent = None
    if _DIALOG is not None:
        try:
            _DIALOG.show()
            _DIALOG.raise_()
            _DIALOG.activateWindow()
            return _DIALOG
        except RuntimeError:
            _DIALOG = None
    _DIALOG = FieldMapDialog(iface, parent)
    _DIALOG.show()
    _DIALOG.raise_()
    _DIALOG.activateWindow()
    return _DIALOG


def _is_group_node(node):
    return node is not None and hasattr(node, "insertGroup")


def _find_group(root):
    shown = tr(_GROUP_NAME)
    found = [None]

    def walk(node):
        for child in list(node.children()):
            if not _is_group_node(child):
                continue
            key = ""
            try:
                key = child.customProperty(_GROUP_PROP) or ""
            except Exception:
                key = ""
            name = ""
            try:
                name = child.name() or ""
            except Exception:
                name = ""
            if key == _GROUP_NAME or name in (_GROUP_NAME, shown):
                found[0] = child
                return
            walk(child)
            if found[0] is not None:
                return

    walk(root)
    return found[0]


def _ensure_group(root):
    group = _find_group(root)
    shown = tr(_GROUP_NAME)
    if group is None:
        group = root.insertGroup(0, shown)
    else:
        try:
            if group.name() != shown:
                group.setName(shown)
        except Exception:
            pass  # nosec
    try:
        group.setCustomProperty(_GROUP_PROP, _GROUP_NAME)
    except Exception:
        pass  # nosec
    return group


def retitle_field_map_legend():
    """Rename the field-mapping group into the current language."""
    try:
        root = QgsProject.instance().layerTreeRoot()
    except Exception:
        return
    shown = tr(_GROUP_NAME)

    def walk(node):
        for child in list(node.children()):
            if not _is_group_node(child):
                continue
            key = ""
            try:
                key = child.customProperty(_GROUP_PROP) or ""
            except Exception:
                key = ""
            if key == _GROUP_NAME and child.name() != shown:
                try:
                    child.setName(shown)
                except Exception:
                    pass  # nosec
            walk(child)

    walk(root)


def _mark_loaded(layer):
    """Remember a layer this tool loaded from a file or the clipboard."""
    if layer is None:
        return
    try:
        _LOADED_IDS.add(layer.id())
    except Exception:
        pass  # nosec
    try:
        layer.setCustomProperty(_LOADED_PROP, "1")
    except Exception:
        pass  # nosec


def _in_field_map_group(layer):
    try:
        node = QgsProject.instance().layerTreeRoot().findLayer(layer.id())
    except Exception:
        return False
    parent = node
    while parent is not None:
        try:
            parent = parent.parent()
        except Exception:
            return False
        if parent is None:
            return False
        try:
            key = parent.customProperty(_GROUP_PROP) or ""
        except Exception:
            key = ""
        if key == _GROUP_NAME:
            return True
    return False


def _loaded_here(layer):
    """True for a file or clipboard layer. Project layers stay false."""
    if layer is None:
        return False
    try:
        if layer.id() in _LOADED_IDS:
            return True
    except Exception:
        pass  # nosec
    try:
        if str(layer.customProperty(_LOADED_PROP) or "") == "1":
            return True
    except Exception:
        pass  # nosec
    return _in_field_map_group(layer)


def _foreground_role():
    try:
        return qt_attr(Qt, "ForegroundRole")
    except Exception:
        return None


def _paint_layer_item(combo, layer, role):
    if role is None or combo.count() < 1:
        return
    color = _RED if _loaded_here(layer) else _GREEN
    combo.setItemData(combo.count() - 1, QBrush(color), role)


def _place_in_group(layer):
    _mark_loaded(layer)
    project = QgsProject.instance()
    root = project.layerTreeRoot()
    group = _ensure_group(root)
    node = None
    try:
        node = root.findLayer(layer.id())
    except Exception:
        node = None
    if node is None:
        try:
            project.addMapLayer(layer, False)
        except TypeError:
            project.addMapLayer(layer)
        else:
            try:
                group.addLayer(layer)
            except Exception:
                root.addLayer(layer)
            return
        try:
            node = root.findLayer(layer.id())
        except Exception:
            node = None
    if node is None or node.parent() is group:
        return
    try:
        clone = node.clone()
        group.insertChildNode(0, clone)
        parent = node.parent()
        if parent is not None:
            parent.removeChildNode(node)
    except Exception:
        pass  # nosec


def _file_layers():
    found = []
    for layer_id in list(_FILE_IDS):
        try:
            layer = QgsProject.instance().mapLayer(layer_id)
        except Exception:
            layer = None
        if isinstance(layer, QgsVectorLayer) and layer.isValid():
            found.append(layer)
    return found


def _file_families():
    found = set()
    for layer in _file_layers():
        family = geometry_family(layer)
        if family:
            found.add(family)
    return found


def _plain_label(family):
    return {
        "all": tr("全部"),
        "point": tr("仅点"),
        "line": tr("仅线"),
        "polygon": tr("仅面"),
    }.get(family, tr("全部"))


def _file_label(family):
    return {
        "all": tr("全部-文件加载"),
        "point": tr("仅点-文件加载"),
        "line": tr("仅线-文件加载"),
        "polygon": tr("仅面-文件加载"),
    }.get(family, tr("全部-文件加载"))


def _family_of(mode):
    text = str(mode or "all")
    if text.startswith("file:"):
        text = text.split(":", 1)[1]
    if text in ("point", "line", "polygon", "all"):
        return text
    return "all"


def _preferred_source_mode(family):
    family = _family_of(family)
    if family == "all":
        if _file_layers():
            return "file:all"
        return "all"
    if family in _file_families():
        return "file:" + family
    return family


def _layer_matches(layer, mode):
    family = _family_of(mode)
    if str(mode or "").startswith("file:"):
        try:
            if layer.id() not in _FILE_IDS:
                return False
        except Exception:
            return False
    if family == "all":
        return True
    return geometry_family(layer) == family


def _feature_count(layer):
    getters = [lambda: layer.featureCount()]
    try:
        provider = layer.dataProvider()
    except Exception:
        provider = None
    if provider is not None:
        getters.append(lambda: provider.featureCount())
    for getter in getters:
        try:
            count = int(getter())
        except Exception:
            continue  # nosec
        if count >= 0:
            return count
    return None


def _layer_label(layer, with_count=False):
    family = geometry_family(layer)
    kind = {
        "point": tr("仅点"),
        "line": tr("仅线"),
        "polygon": tr("仅面"),
    }.get(family, tr("其他"))
    try:
        wkb = QgsWkbTypes.displayString(layer.wkbType())
    except Exception:
        wkb = ""
    try:
        name = layer.name() or ""
    except Exception:
        name = ""
    if with_count:
        count = _feature_count(layer)
        name = "%s(%s)" % (name, count if count is not None else "?")
    return "%s [%s / %s]" % (name, wkb, kind)


def _vector_layers(mode):
    found = []
    try:
        layers = list(QgsProject.instance().mapLayers().values())
    except Exception:
        layers = []
    for layer in layers:
        if not isinstance(layer, QgsVectorLayer):
            continue
        try:
            if not layer.isValid():
                continue
        except Exception:
            continue  # nosec
        if _layer_matches(layer, mode):
            found.append(layer)
    found.sort(key=lambda item: (item.name() or "").lower())
    return found


class _NoWheelCombo(QComboBox):
    def wheelEvent(self, event):
        event.ignore()


class _LayerPick(QDialog):
    def __init__(self, sublayers, parent=None):
        super().__init__(parent)
        self.setWindowTitle(tr("选择要加载的图层"))
        self.sublayers = list(sublayers or [])
        self.setMinimumWidth(420)
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(tr("文件包含多个图层，请勾选要加载的图层：")))
        self.list_widget = QListWidget(self)
        flag = qt_attr(Qt, "ItemIsUserCheckable") | qt_attr(Qt, "ItemIsEnabled")
        checked = qt_attr(Qt, "Checked")
        role = user_role()
        for index, sub in enumerate(self.sublayers):
            item = QListWidgetItem(sublayer_label(sub, index))
            item.setFlags(item.flags() | flag)
            item.setCheckState(checked)
            item.setData(role, index)
            self.list_widget.addItem(item)
        layout.addWidget(self.list_widget, 1)
        row = QHBoxLayout()
        self.btn_all = QPushButton(tr("全选"), self)
        self.btn_none = QPushButton(tr("全不选"), self)
        row.addWidget(self.btn_all)
        row.addWidget(self.btn_none)
        row.addStretch(1)
        layout.addLayout(row)
        buttons = QDialogButtonBox(
            qt_attr(QDialogButtonBox, "Ok") | qt_attr(QDialogButtonBox, "Cancel")
        )
        ok_button = buttons.button(qt_attr(QDialogButtonBox, "Ok"))
        cancel_button = buttons.button(qt_attr(QDialogButtonBox, "Cancel"))
        if ok_button is not None:
            ok_button.setText(tr("确定"))
        if cancel_button is not None:
            cancel_button.setText(tr("取消"))
        buttons.accepted.connect(self._accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        self.btn_all.clicked.connect(lambda: self._set_all(True))
        self.btn_none.clicked.connect(lambda: self._set_all(False))
        self._role = role
        apply_direction(self)

    def _set_all(self, on):
        state = qt_attr(Qt, "Checked" if on else "Unchecked")
        for row in range(self.list_widget.count()):
            self.list_widget.item(row).setCheckState(state)

    def chosen(self):
        checked = enum_int(qt_attr(Qt, "Checked"))
        found = []
        for row in range(self.list_widget.count()):
            item = self.list_widget.item(row)
            if enum_int(item.checkState()) != checked:
                continue
            index = item.data(self._role)
            try:
                index = int(index)
            except (TypeError, ValueError):
                continue  # nosec
            if 0 <= index < len(self.sublayers):
                found.append(self.sublayers[index])
        return found

    def _accept(self):
        if not self.chosen():
            report(self, tr("字段映射复制"), tr("请至少勾选一个图层。"), warning=True)
            return
        self.accept()


class FieldMapDialog(QDialog):
    def __init__(self, iface, parent=None):
        super().__init__(parent)
        self._iface = iface
        self._syncing = False
        self._building = False
        self._fill_stats = {}
        self._fill_layer_id = None
        self.setWindowTitle(tr("字段映射复制"))
        self.resize(980, 640)
        self._build()
        self.retranslate()
        subscribe(self, self.retranslate)
        self._rebuild_filters()
        self._refresh_layers()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)
        self.layer_box = QGroupBox(self)
        form = QFormLayout(self.layer_box)
        self.source_filter = _NoWheelCombo(self)
        self.target_filter = _NoWheelCombo(self)
        self.source_combo = _NoWheelCombo(self)
        self.target_combo = _NoWheelCombo(self)
        source_row = QHBoxLayout()
        source_row.addWidget(self.source_filter)
        source_row.addWidget(self.source_combo, 1)
        self.load_file_btn = QPushButton(self)
        self.load_clip_btn = QPushButton(self)
        source_row.addWidget(self.load_file_btn)
        source_row.addWidget(self.load_clip_btn)
        target_row = QHBoxLayout()
        target_row.addWidget(self.target_filter)
        target_row.addWidget(self.target_combo, 1)
        self.source_caption = QLabel(self)
        self.target_caption = QLabel(self)
        form.addRow(self.source_caption, source_row)
        form.addRow(self.target_caption, target_row)
        layout.addWidget(self.layer_box)

        self.lbl_unused = QLabel(self)
        self.lbl_unused.setWordWrap(True)
        self.lbl_unused.setTextFormat(qt_attr(Qt, "RichText"))
        unused_box = QScrollArea(self)
        unused_box.setWidget(self.lbl_unused)
        unused_box.setWidgetResizable(True)
        unused_box.setMaximumHeight(48)
        unused_box.setHorizontalScrollBarPolicy(qt_attr(Qt, "ScrollBarAlwaysOff"))
        layout.addWidget(unused_box)

        self.chk_fuzzy = QCheckBox(self)
        self.chk_fuzzy.setChecked(True)
        self.chk_hide_matched = QCheckBox(self)
        self.chk_hide_matched.setChecked(True)
        self.auto_match_btn = QPushButton(self)
        self.clear_map_btn = QPushButton(self)
        self.refresh_btn = QPushButton(self)
        self.transfer_btn = QPushButton(self)
        buttons = QHBoxLayout()
        buttons.addWidget(self.chk_fuzzy)
        buttons.addWidget(self.chk_hide_matched)
        buttons.addWidget(self.auto_match_btn)
        buttons.addWidget(self.clear_map_btn)
        buttons.addStretch(1)
        buttons.addWidget(self.refresh_btn)
        buttons.addWidget(self.transfer_btn)
        layout.addLayout(buttons)

        self.mapping_table = QTableWidget(0, 4, self)
        header = self.mapping_table.horizontalHeader()
        header.setSectionResizeMode(0, qt_attr(QHeaderView, "Stretch"))
        header.setSectionResizeMode(1, qt_attr(QHeaderView, "ResizeToContents"))
        header.setSectionResizeMode(2, qt_attr(QHeaderView, "Stretch"))
        header.setSectionResizeMode(3, qt_attr(QHeaderView, "Stretch"))
        self.mapping_table.setSelectionBehavior(qt_attr(QAbstractItemView, "SelectRows"))
        self.mapping_table.setEditTriggers(qt_attr(QAbstractItemView, "NoEditTriggers"))
        self.mapping_table.setSizePolicy(qt_attr(QSizePolicy, "Expanding"), qt_attr(QSizePolicy, "Expanding"))
        layout.addWidget(self.mapping_table, 1)

        self.opt_box = QGroupBox(self)
        opt_row = QHBoxLayout(self.opt_box)
        self.only_selected_cb = QCheckBox(self)
        self.reproject_cb = QCheckBox(self)
        self.reproject_cb.setChecked(True)
        opt_row.addWidget(self.only_selected_cb)
        opt_row.addWidget(self.reproject_cb)
        opt_row.addStretch(1)
        layout.addWidget(self.opt_box)

        self.source_filter.currentIndexChanged.connect(self._on_source_filter)
        self.target_filter.currentIndexChanged.connect(self._on_target_filter)
        self.source_combo.currentIndexChanged.connect(self._on_layer_changed)
        self.target_combo.currentIndexChanged.connect(self._on_layer_changed)
        self.chk_hide_matched.toggled.connect(self._rebuild_source_combos)
        self.auto_match_btn.clicked.connect(self._auto_match)
        self.clear_map_btn.clicked.connect(self._clear_mapping)
        self.refresh_btn.clicked.connect(self._refresh_all)
        self.load_file_btn.clicked.connect(self._load_from_file)
        self.load_clip_btn.clicked.connect(self._load_from_clipboard)
        self.transfer_btn.clicked.connect(self._run_transfer)

    def retranslate(self, *_args):
        self.setWindowTitle(tr("字段映射复制"))
        self.layer_box.setTitle(tr("图层选择"))
        self.source_caption.setText(tr("源图层"))
        self.target_caption.setText(tr("目标图层"))
        self.load_file_btn.setText(tr("从文件加载…"))
        self.load_clip_btn.setText(tr("从剪贴板加载"))
        self.load_clip_btn.setToolTip(
            tr("读取另一 QGIS 里「复制要素」放到剪贴板的内容，生成临时图层作为源。只包含当时选中的要素；坐标系在加载时指定。")
        )
        self.chk_fuzzy.setText(tr("模糊匹配"))
        self.chk_fuzzy.setToolTip(
            tr("用于「按名称自动匹配」：去掉空格或下划线后仍唯一，或一方名称包含另一方且只能唯一配对时才自动填入。")
        )
        self.chk_hide_matched.setText(tr("隐藏已匹配源字段"))
        self.chk_hide_matched.setToolTip(
            tr("开启时，已经配给某一目标字段的源字段不再出现在其它行。关闭后可以把同一源字段配给多个目标字段，重复项会标红。")
        )
        self.auto_match_btn.setText(tr("按名称自动匹配"))
        self.clear_map_btn.setText(tr("清空映射"))
        self.refresh_btn.setText(tr("刷新图层列表"))
        self.transfer_btn.setText(tr("开始复制"))
        self.mapping_table.setHorizontalHeaderLabels([
            tr("目标字段"),
            tr("目标类型"),
            tr("目标别名"),
            tr("源字段"),
        ])
        self.opt_box.setTitle(tr("复制选项"))
        self.only_selected_cb.setText(tr("仅复制源图层中选中的要素"))
        self.reproject_cb.setText(tr("坐标系不同时自动重投影到目标图层"))
        apply_direction(self)
        retitle_field_map_legend()
        if self.source_filter.count():
            self._rebuild_filters()
            self._refresh_layers()

    def showEvent(self, event):
        super(FieldMapDialog, self).showEvent(event)
        self._rebuild_filters()
        self._refresh_layers()

    def closeEvent(self, event):
        global _DIALOG
        if _DIALOG is self:
            _DIALOG = None
        super(FieldMapDialog, self).closeEvent(event)

    def _rebuild_filters(self):
        source_mode = self.source_filter.currentData() or "all"
        target_mode = self.target_filter.currentData() or "all"
        families = _file_families()
        files = _file_layers()
        self._syncing = True
        self.source_filter.blockSignals(True)
        self.target_filter.blockSignals(True)
        self.source_filter.clear()
        self.target_filter.clear()
        for family in ("all", "point", "line", "polygon"):
            self.source_filter.addItem(_plain_label(family), family)
            self.target_filter.addItem(_plain_label(family), family)
        if files:
            self.source_filter.addItem(_file_label("all"), "file:all")
            for family in ("point", "line", "polygon"):
                if family in families:
                    self.source_filter.addItem(_file_label(family), "file:" + family)
        self._select_mode(self.source_filter, source_mode)
        self._select_mode(self.target_filter, _family_of(target_mode))
        self.source_filter.blockSignals(False)
        self.target_filter.blockSignals(False)
        self._syncing = False

    def _select_mode(self, combo, mode):
        mode = str(mode or "all")
        index = combo.findData(mode)
        if index < 0:
            index = combo.findData(_family_of(mode))
        if index < 0:
            index = 0
        combo.setCurrentIndex(index)

    def _on_source_filter(self, _index):
        if self._syncing:
            return
        family = _family_of(self.source_filter.currentData())
        self._syncing = True
        self._select_mode(self.target_filter, family)
        self._syncing = False
        self._refresh_layers()

    def _on_target_filter(self, _index):
        if self._syncing:
            return
        mode = _preferred_source_mode(self.target_filter.currentData())
        self._syncing = True
        self._select_mode(self.source_filter, mode)
        self._syncing = False
        self._refresh_layers()

    def _refresh_all(self):
        self._rebuild_filters()
        self._refresh_layers()

    def _refresh_layers(self):
        source_id = self.source_combo.currentData()
        target_id = self.target_combo.currentData()
        self.source_combo.blockSignals(True)
        self.target_combo.blockSignals(True)
        self.source_combo.clear()
        self.target_combo.clear()
        role = _foreground_role()
        for layer in _vector_layers(self.source_filter.currentData() or "all"):
            self.source_combo.addItem(_layer_label(layer, with_count=True), layer.id())
            _paint_layer_item(self.source_combo, layer, role)
        for layer in _vector_layers(self.target_filter.currentData() or "all"):
            self.target_combo.addItem(_layer_label(layer), layer.id())
            _paint_layer_item(self.target_combo, layer, role)
        self._restore_combo(self.source_combo, source_id)
        self._restore_combo(self.target_combo, target_id)
        self.source_combo.blockSignals(False)
        self.target_combo.blockSignals(False)
        self._rebuild_mapping_table()

    def _restore_combo(self, combo, layer_id):
        if not layer_id:
            combo.setCurrentIndex(-1 if combo.count() else 0)
            return
        index = combo.findData(layer_id)
        combo.setCurrentIndex(index if index >= 0 else (-1 if combo.count() else 0))

    def _current_layer(self, combo):
        layer_id = combo.currentData()
        if not layer_id:
            return None
        try:
            layer = QgsProject.instance().mapLayer(layer_id)
        except Exception:
            return None
        if isinstance(layer, QgsVectorLayer):
            return layer
        return None

    def _on_layer_changed(self, _index):
        if self._building:
            return
        self._rebuild_mapping_table()

    def _source_names(self):
        layer = self._current_layer(self.source_combo)
        if layer is None:
            return []
        try:
            return [field.name() for field in layer.fields()]
        except Exception:
            return []

    def _fill_for_source(self):
        layer = self._current_layer(self.source_combo)
        if layer is None:
            self._fill_stats = {}
            self._fill_layer_id = None
            return {}
        if self._fill_layer_id == layer.id() and self._fill_stats:
            return self._fill_stats
        self._fill_stats = field_fill_stats(layer)
        self._fill_layer_id = layer.id()
        return self._fill_stats

    def _source_field_label(self, name):
        filled, total = self._fill_for_source().get(name, (0, 0))
        return "%s(%d/%d)" % (name, filled, total)

    def _make_source_combo(self, keep_name="", used_others=None):
        combo = _NoWheelCombo()
        combo.addItem(tr(_SKIP), "")
        hide_used = self.chk_hide_matched.isChecked()
        used_others = used_others or set()
        for name in self._source_names():
            if hide_used and name and name != keep_name and name in used_others:
                continue
            combo.addItem(self._source_field_label(name), name)
        if keep_name and combo.findData(keep_name) < 0:
            combo.addItem(self._source_field_label(keep_name), keep_name)
        combo.currentIndexChanged.connect(self._on_mapping_changed)
        return combo

    def _on_mapping_changed(self, _index):
        if self._building:
            return
        self._remember_visible()
        self._rebuild_source_combos()

    def _iter_combos(self):
        for row in range(self.mapping_table.rowCount()):
            combo = self.mapping_table.cellWidget(row, 3)
            if combo is not None:
                yield row, combo

    def _target_name(self, row):
        item = self.mapping_table.item(row, 0)
        if item is None:
            return ""
        return str(item.data(user_role()) or item.text() or "")

    def _remember_visible(self):
        for row, combo in self._iter_combos():
            name = self._target_name(row)
            if not name:
                continue
            _MEMORY[name] = combo.currentData() or ""

    def _rebuild_source_combos(self):
        if self._building:
            return
        rows = list(self._iter_combos())
        used_map = {row: (combo.currentData() or "") for row, combo in rows}
        self._building = True
        for row, _combo in rows:
            keep = used_map.get(row) or ""
            used_others = set(name for other, name in used_map.items() if other != row and name)
            combo = self._make_source_combo(keep_name=keep, used_others=used_others)
            index = combo.findData(keep) if keep else 0
            combo.blockSignals(True)
            combo.setCurrentIndex(index if index >= 0 else 0)
            combo.blockSignals(False)
            self.mapping_table.setCellWidget(row, 3, combo)
        self._building = False
        self._refresh_status()

    def _refresh_status(self):
        source_names = self._source_names()
        used = []
        for _row, combo in self._iter_combos():
            used.append(combo.currentData() or "")
        counts = Counter(name for name in used if name)
        dup_names = {name for name, count in counts.items() if count > 1}
        normal = _text_color(self)
        for row, combo in self._iter_combos():
            name = combo.currentData() or ""
            item = self.mapping_table.item(row, 0)
            if item is not None:
                font = QFont(item.font())
                font.setBold(not name)
                item.setFont(font)
                item.setForeground(QBrush(_RED if not name else normal))
            if name in dup_names:
                combo.setStyleSheet(_DUP_STYLE)
                combo.setToolTip(tr("源字段「%s」已被 %d 个目标字段使用") % (name, counts[name]))
            else:
                combo.setStyleSheet("")
                combo.setToolTip(self._source_field_label(name) if name else "")
        lines = []
        unused = [name for name in source_names if name not in counts]
        if self._current_layer(self.source_combo) is None:
            lines.append(tr("未匹配源字段：请先选择源图层"))
        elif not unused:
            lines.append(tr("未匹配源字段：无"))
        else:
            parts = ['<span style="color:#37474f;">%s</span>' % html.escape(name) for name in unused]
            lines.append(tr("未匹配源字段（%d）：%s") % (len(unused), tr("、").join(parts)))
        if dup_names:
            dup_parts = [
                '<span style="color:#c62828; font-weight:bold;">%s（%d）</span>'
                % (html.escape(name), counts[name])
                for name in source_names
                if name in dup_names
            ]
            lines.append(tr("重复使用源字段（%d）：%s") % (len(dup_names), tr("、").join(dup_parts)))
        self.lbl_unused.setText("<br>".join(lines))

    def _rebuild_mapping_table(self):
        self._building = True
        self._fill_stats = {}
        self._fill_layer_id = None
        target = self._current_layer(self.target_combo)
        self.mapping_table.setRowCount(0)
        if target is None:
            self._building = False
            self._refresh_status()
            return
        try:
            fields = list(target.fields())
        except Exception:
            fields = []
        self.mapping_table.setRowCount(len(fields))
        role = user_role()
        for row, field in enumerate(fields):
            name = field.name()
            name_item = QTableWidgetItem(name)
            name_item.setData(role, name)
            self.mapping_table.setItem(row, 0, name_item)
            self.mapping_table.setItem(row, 1, QTableWidgetItem(field_type_label(field)))
            try:
                alias = field.alias() or ""
            except Exception:
                alias = ""
            self.mapping_table.setItem(row, 2, QTableWidgetItem(alias or "—"))
            keep = _MEMORY.get(name, "")
            if keep and keep not in self._source_names():
                keep = ""
            combo = self._make_source_combo(keep_name=keep)
            combo.blockSignals(True)
            index = combo.findData(keep) if keep else 0
            combo.setCurrentIndex(index if index >= 0 else 0)
            combo.blockSignals(False)
            self.mapping_table.setCellWidget(row, 3, combo)
        self._building = False
        self._rebuild_source_combos()

    def _auto_match(self):
        target = self._current_layer(self.target_combo)
        if target is None:
            return
        try:
            names = [field.name() for field in target.fields()]
        except Exception:
            names = []
        mapping = auto_match_target_to_source(
            names,
            self._source_names(),
            fuzzy=self.chk_fuzzy.isChecked(),
        )
        for name in names:
            _MEMORY[name] = mapping.get(name, "")
        self._rebuild_mapping_table()

    def _clear_mapping(self):
        for row, _combo in self._iter_combos():
            name = self._target_name(row)
            if name:
                _MEMORY[name] = ""
        self._building = True
        for _row, combo in self._iter_combos():
            combo.setCurrentIndex(0)
        self._building = False
        self._rebuild_source_combos()

    def _collect_mapping(self):
        mapping = {}
        for row, combo in self._iter_combos():
            source_name = combo.currentData() or ""
            target_name = self._target_name(row)
            if target_name and source_name:
                mapping[target_name] = source_name
        return mapping

    def _set_source_mode(self, mode):
        self._syncing = True
        self._select_mode(self.source_filter, mode)
        self._select_mode(self.target_filter, _family_of(mode))
        self._syncing = False
        self._refresh_layers()

    def _select_source_layer(self, layer):
        if layer is None:
            return
        self._refresh_layers()
        index = self.source_combo.findData(layer.id())
        if index >= 0:
            self.source_combo.setCurrentIndex(index)

    def _load_from_file(self):
        path, _chosen = QFileDialog.getOpenFileName(
            self, tr("选择矢量文件"), "", open_filter()
        )
        if not path:
            return
        sublayers = query_file_sublayers(path)
        if not sublayers:
            report(self, tr("字段映射复制"), tr("无法读取该文件，或文件里没有矢量图层。"), warning=True)
            return
        if len(sublayers) == 1:
            chosen = sublayers
        else:
            dialog = _LayerPick(sublayers, self)
            if not accepted(run_dialog(dialog)):
                return
            chosen = dialog.chosen()
            if not chosen:
                return
        loaded = []
        errors = []
        for sub in chosen:
            layer, error = load_vector_layer(path, sub)
            if layer is None:
                errors.append(error or tr("无法读取图层「%s」。") % sublayer_label(sub, 0))
                continue
            _place_in_group(layer)
            loaded.append(layer)
        if not loaded:
            report(self, tr("字段映射复制"), "\n".join(errors) or tr("无法读取图层「%s」。") % path, warning=True)
            return
        del _FILE_IDS[:]
        for layer in loaded:
            _FILE_IDS.append(layer.id())
        self._rebuild_filters()
        families = []
        for layer in loaded:
            family = geometry_family(layer)
            if family and family not in families:
                families.append(family)
        mode = "file:" + families[0] if len(families) == 1 else "file:all"
        self._set_source_mode(mode)
        if len(loaded) == 1:
            self._select_source_layer(loaded[0])
        text = tr("已加载 %d 个图层。") % len(loaded)
        if errors:
            text = text + "\n" + "\n".join(errors)
        report(self, tr("字段映射复制"), text, warning=bool(errors))

    def _load_from_clipboard(self):
        prepared, error = prepare_clipboard_features(read_clipboard_text())
        if error:
            report(self, tr("字段映射复制"), error, warning=True)
            return
        crs = ask_clipboard_crs(self)
        if crs is None:
            return
        try:
            valid = crs.isValid()
        except Exception:
            valid = False
        if not valid:
            report(self, tr("字段映射复制"), tr("请指定有效的坐标系。"), warning=True)
            return
        layer, info, error = build_clipboard_layer(prepared, crs)
        if error or layer is None:
            report(self, tr("字段映射复制"), error or tr("无法从剪贴板创建图层。"), warning=True)
            return
        _place_in_group(layer)
        family = geometry_family(layer) or "all"
        self._syncing = True
        self._select_mode(self.source_filter, family)
        self._select_mode(self.target_filter, family)
        self._syncing = False
        self._refresh_layers()
        self._select_source_layer(layer)
        lines = [
            tr("已从剪贴板加载 %d 条要素到「%s」。") % (info.get("added") or 0, layer.name()),
            tr("坐标系：%s。该临时图层已作为源图层。") % (info.get("crs_text") or tr("已指定")),
        ]
        if info.get("skipped_empty"):
            lines.append(tr("跳过空几何 %d 条。") % info["skipped_empty"])
        if info.get("skipped_invalid"):
            lines.append(tr("跳过无法识别的几何 %d 条。") % info["skipped_invalid"])
        if info.get("skipped_other"):
            lines.append(tr("跳过几何类型不同的要素 %d 条。") % info["skipped_other"])
        report(self, tr("字段映射复制"), "\n".join(lines))

    def _run_transfer(self):
        self._remember_visible()
        source = self._current_layer(self.source_combo)
        target = self._current_layer(self.target_combo)
        if source is None or target is None:
            report(self, tr("字段映射复制"), tr("请先选择源图层和目标图层。"), warning=True)
            return
        if source.id() == target.id():
            report(self, tr("字段映射复制"), tr("源图层与目标图层不能相同。"), warning=True)
            return
        allow_mismatch = False
        if not geometry_types_compatible(source, target):
            if not ask(self, tr("字段映射复制"), tr("源与目标几何类型不同，仍要继续吗？")):
                return
            allow_mismatch = True
        mapping = self._collect_mapping()
        if not mapping:
            if not ask(self, tr("字段映射复制"), tr("未配置字段映射，将只复制几何。是否继续？")):
                return
        result = transfer_features(
            source,
            target,
            mapping,
            only_selected=self.only_selected_cb.isChecked(),
            reproject=self.reproject_cb.isChecked(),
            allow_mismatch=allow_mismatch,
        )
        if not result.get("success"):
            report(
                self,
                tr("字段映射复制"),
                "\n".join(result.get("errors") or [tr("写入目标图层失败。")]),
                warning=True,
            )
            return
        text = tr("已写入 %d 条，跳过 %d 条。") % (
            result.get("copied") or 0,
            result.get("skipped") or 0,
        )
        report(self, tr("字段映射复制"), text)
        try:
            self._iface.mapCanvas().refresh()
        except Exception:
            pass  # nosec
