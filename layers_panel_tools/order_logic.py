# -*- coding: utf-8 -*-
"""Toolbar order rules with no Qt dependency, so they can be checked outside QGIS."""

SETTINGS_ID = "lpt:settings"
SEP_PREFIX = "lpt:sep:"
MAX_ROWS = 10
# 首次安装和「恢复默认」时不勾选。默认勾选的按钮不在这张表里：
# 标注、图层管理、编辑记录、批量导出、按多边形选择、要素数、图层开关、
# 闪烁定位、图层操作、分类导出。
# 底图切换、批量选择图层、独显图层、线标注、自定义标注默认不勾选。
# 已经保存过工具条的用户保持原勾选；这张表只作用于首次安装、恢复默认，
# 以及存档里还没有的新按钮。
DEFAULT_HIDDEN = (
    "lpt:basemap",
    "lpt:select",
    "lpt:solo",
    "lpt:line_ends",
    "lpt:field_label",
    "lpt:multiline",
    "lpt:line_dir",
    "lpt:quick_classify",
    "lpt:field_map",
    "lpt:organize",
    "lpt:repair",
    "lpt:find",
    "lpt:show_all",
    "lpt:hide_all",
    "lpt:move",
    "lpt:opacity",
    "lpt:style",
    "lpt:rename",
    "lpt:copy_files",
    "lpt:layer_tags",
    "lpt:scale_check",
    "lpt:perf",
)

# 图层面板工具设置里列表顺序：先默认显示的插件按钮，再默认隐藏的，与 tools.extra_actions 一致。
DEFAULT_PLUGIN_ORDER = (
    "lpt:labels",
    "lpt:layer_manager",
    "lpt:edit_timeline",
    "lpt:export",
    "lpt:poly_select",
    "lpt:feature_count",
    "lpt:switch",
    "lpt:flash",
    "lpt:layer_ops",
    "lpt:class_export",
    "lpt:basemap",
    "lpt:select",
    "lpt:solo",
    "lpt:line_ends",
    "lpt:field_label",
    "lpt:multiline",
    "lpt:line_dir",
    "lpt:quick_classify",
    "lpt:field_map",
    "lpt:organize",
    "lpt:repair",
    "lpt:find",
    "lpt:show_all",
    "lpt:hide_all",
    "lpt:move",
    "lpt:opacity",
    "lpt:style",
    "lpt:rename",
    "lpt:copy_files",
    "lpt:layer_tags",
    "lpt:scale_check",
    "lpt:perf",
)


def is_separator(button_id):
    return str(button_id).startswith(SEP_PREFIX)


def is_ephemeral(button_id):
    """Unmatched native buttons get tip:/slot: ids for the session only. Never treat them as a layout reset."""
    token = str(button_id or "")
    return token.startswith("tip:") or token.startswith("slot:")


def strip_ephemeral(order):
    """Drop tip:/slot: ids so one unmatched button cannot wipe the saved toolbar layout."""
    return [str(item) for item in (order or []) if str(item) and not is_ephemeral(item)]


def merge_order(saved_order, current_ids, original_ids):
    """Keep a saved order. Buttons that were not in it are appended in the default order."""
    current = set(current_ids)
    result = []
    seen = set()
    for item in saved_order or []:
        item = str(item)
        if item in seen or is_ephemeral(item):
            continue
        if is_separator(item) or item in current:
            result.append(item)
            seen.add(item)
    for item in original_ids:
        if item in seen or item not in current:
            continue
        result.append(item)
        seen.add(item)
    return result


def clean_hidden(hidden, order, pinned=None):
    if pinned is None:
        pinned = (SETTINGS_ID,)
    pinned = set(pinned)
    allowed = set(order)
    result = []
    for item in hidden or []:
        item = str(item)
        if item in result or item not in allowed:
            continue
        if item in pinned or is_separator(item):
            continue
        result.append(item)
    return result


def clean_rows(rows, order):
    """Each button sits on row 1..MAX_ROWS. Missing values stay on row 1."""
    source = rows or {}
    result = {}
    for item in order:
        try:
            number = int(source.get(item, 1))
        except (TypeError, ValueError):
            number = 1
        if number < 1:
            number = 1
        if number > MAX_ROWS:
            number = MAX_ROWS
        result[str(item)] = number
    return result


def clean_titles(titles, order):
    """按钮的自定义标题。子功能（lpt:按钮:功能）跟着保存，即使不在排序表里。"""
    source = titles or {}
    allowed = set(str(item) for item in order)
    result = {}
    for key, value in source.items():
        text = str(value or "").strip()
        if not text:
            continue
        key = str(key)
        is_sub = key.startswith("lpt:") and key.count(":") >= 2 and not is_separator(key)
        if key in allowed or is_sub:
            result[key] = text
    return result


def factory_hidden(order):
    """Buttons that stay off until the user checks them."""
    allowed = set(str(item) for item in order or [])
    return [item for item in DEFAULT_HIDDEN if item in allowed]


def factory_row(button_id):
    """Native QGIS row 1; default-on plugin buttons row 2; default-off plugin row 3."""
    bid = str(button_id)
    if bid.startswith("tp:"):
        return 2
    if not bid.startswith("lpt:"):
        return 1
    if bid == SETTINGS_ID:
        return 2
    if bid in DEFAULT_HIDDEN:
        return 3
    return 2


def sort_plugin_tools(tool_ids):
    """Put plugin tool ids in DEFAULT_PLUGIN_ORDER; unknown ids keep relative order at end."""
    order_index = {bid: index for index, bid in enumerate(DEFAULT_PLUGIN_ORDER)}
    extras = []
    sorted_known = []
    for bid in tool_ids:
        bid = str(bid)
        if bid in order_index:
            sorted_known.append((order_index[bid], bid))
        else:
            extras.append(bid)
    sorted_known.sort(key=lambda pair: pair[0])
    return [bid for _index, bid in sorted_known] + extras


def hidden_for_load(saved_order, stored_hidden, order):
    """First launch uses the factory set. A button never saved before stays off if it is in that set."""
    if not saved_order:
        return factory_hidden(order)
    hidden = list(stored_hidden or [])
    known = set(str(item) for item in saved_order)
    for item in factory_hidden(order):
        if item not in known and item not in hidden:
            hidden.append(item)
    return hidden


def self_check():
    original = ["a", "b", "c", "s"]
    current = set(original)
    assert merge_order(["c", "a", "s"], current, original) == ["c", "a", "s", "b"]  # nosec
    assert merge_order(["c", "z", "a"], current, original) == ["c", "a", "b", "s"]  # nosec
    assert merge_order([], current, original) == ["a", "b", "c", "s"]  # nosec
    assert merge_order(["c", "b", "a"], current, original) == ["c", "b", "a", "s"]  # nosec
    with_sep = merge_order(["a", "lpt:sep:1", "c"], current, original)
    assert with_sep == ["a", "lpt:sep:1", "c", "b", "s"]  # nosec
    assert clean_hidden(  # nosec
        [SETTINGS_ID, "b", "lpt:sep:1", "missing"],
        ["a", "b", SETTINGS_ID, "lpt:sep:1"],
    ) == ["b"]
    assert clean_rows({"a": 3, "b": 99, "z": 2}, ["a", "b", "s"]) == {"a": 3, "b": MAX_ROWS, "s": 1}  # nosec
    assert clean_rows(None, ["a"]) == {"a": 1}  # nosec
    assert clean_titles({"a": " Custom ", "b": "  ", "z": "x"}, ["a", "b"]) == {"a": "Custom"}  # nosec
    assert clean_titles(
        {"lpt:labels:all_on": "X", "lpt:labels": "Y", "lpt:sep:1": "Z", "native:1": "N"},
        ["lpt:labels"],
    ) == {"lpt:labels:all_on": "X", "lpt:labels": "Y"}  # nosec
    order = ["lpt:labels", "lpt:find", "lpt:settings"]
    assert factory_hidden(order) == ["lpt:find"]  # nosec
    assert hidden_for_load(None, [], order) == ["lpt:find"]  # nosec
    assert hidden_for_load(["lpt:labels"], [], order) == ["lpt:find"]  # nosec
    assert hidden_for_load(["lpt:find", "lpt:labels"], [], order) == []  # nosec
    assert hidden_for_load(["lpt:find"], ["lpt:find"], order) == ["lpt:find"]  # nosec
    assert factory_row("native:1") == 1  # nosec
    assert factory_row("lpt:labels") == 2  # nosec
    assert factory_row("lpt:find") == 3  # nosec
    assert factory_row(SETTINGS_ID) == 2  # nosec
    assert sort_plugin_tools(["lpt:find", "lpt:labels"]) == ["lpt:labels", "lpt:find"]  # nosec
    assert "lpt:multiline" in DEFAULT_PLUGIN_ORDER  # nosec
    assert "lpt:multiline" in DEFAULT_HIDDEN  # nosec
    assert "lpt:line_dir" in DEFAULT_PLUGIN_ORDER  # nosec
    assert "lpt:line_dir" in DEFAULT_HIDDEN  # nosec
    assert "lpt:quick_classify" in DEFAULT_PLUGIN_ORDER  # nosec
    assert "lpt:quick_classify" in DEFAULT_HIDDEN  # nosec
    assert factory_row("tp:demo") == 2  # nosec
    assert "tp:demo" not in DEFAULT_PLUGIN_ORDER  # nosec
    kept = merge_order(["lpt:labels", "tp:demo", "lpt:multiline"], {"lpt:labels", "lpt:multiline", "tp:demo"}, ["lpt:labels", "lpt:multiline"])
    assert kept == ["lpt:labels", "tp:demo", "lpt:multiline"]  # nosec

    assert factory_row("lpt:basemap") == 3  # nosec
    assert factory_row("lpt:select") == 3  # nosec
    assert factory_row("lpt:solo") == 3  # nosec
    assert factory_row("lpt:line_ends") == 3  # nosec
    assert factory_row("lpt:field_label") == 3  # nosec
    assert "lpt:field_label" in DEFAULT_HIDDEN  # nosec
    assert "lpt:basemap" in DEFAULT_HIDDEN  # nosec
    # A button the user already saved stays as they left it. A new id is off.
    assert "lpt:basemap" not in hidden_for_load(  # nosec
        ["lpt:basemap", "lpt:labels"],
        [],
        ["lpt:basemap", "lpt:labels", "lpt:field_label"],
    )
    assert "lpt:field_label" in hidden_for_load(  # nosec
        ["lpt:basemap", "lpt:labels"],
        [],
        ["lpt:basemap", "lpt:labels", "lpt:field_label"],
    )
    assert "lpt:field_map" in DEFAULT_PLUGIN_ORDER  # nosec
    assert "lpt:field_map" in DEFAULT_HIDDEN  # nosec
    assert factory_row("lpt:field_map") == 3  # nosec
    assert DEFAULT_PLUGIN_ORDER.index("lpt:field_map") == DEFAULT_PLUGIN_ORDER.index("lpt:quick_classify") + 1  # nosec
    assert factory_row("lpt:multiline") == 3  # nosec
    assert sort_plugin_tools(["lpt:organize", "lpt:quick_classify", "lpt:line_dir", "lpt:multiline", "lpt:class_export"]) == [
        "lpt:class_export",
        "lpt:multiline",
        "lpt:line_dir",
        "lpt:quick_classify",
        "lpt:organize",
    ]  # nosec
    assert is_ephemeral("tip:deadbeef") and is_ephemeral("slot:3")  # nosec
    assert not is_ephemeral("obj:mActionAddGroup")  # nosec
    assert strip_ephemeral(["lpt:labels", "tip:aa", "slot:1", "lpt:find"]) == ["lpt:labels", "lpt:find"]  # nosec
    # One tip:/slot: in a saved order must not discard the rest.
    assert merge_order(  # nosec
        ["lpt:labels", "tip:aa", "lpt:find"],
        {"lpt:labels", "lpt:find", "lpt:settings"},
        ["lpt:labels", "lpt:find", "lpt:settings"],
    ) == ["lpt:labels", "lpt:find", "lpt:settings"]
    return True
