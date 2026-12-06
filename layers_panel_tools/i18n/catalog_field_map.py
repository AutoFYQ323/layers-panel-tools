# -*- coding: utf-8 -*-
"""Translations for field-mapping copy. Keys must match tr() literals."""


def _rows():
    rows = []

    def add(zh, en, es, fr, ar, de):
        rows.append((zh, en, es, fr, ar, de))

    add(
        "按字段对照，把源图层的要素复制到目标图层。可从文件或剪贴板加载源图层。这次的对照会记住，关掉 QGIS 后清空。",
        "Copy features from a source layer to a target layer by field mapping. The source can be loaded from a file or the clipboard. This mapping is remembered until QGIS closes.",
        "Copia entidades de una capa de origen a una de destino según los campos. El origen puede cargarse desde un archivo o el portapapeles. La correspondencia se recuerda hasta cerrar QGIS.",
        "Copiez les entités d’une couche source vers une couche cible selon les champs. La source peut venir d’un fichier ou du presse-papiers. La correspondance est retenue jusqu’à la fermeture de QGIS.",
        "انسخ المعالم من طبقة مصدر إلى طبقة هدف وفق الحقول. يمكن تحميل المصدر من ملف أو من الحافظة. تُحفظ المطابقة حتى إغلاق QGIS.",
        "Objekte anhand der Feldzuordnung von einem Quelllayer in einen Ziellayer kopieren. Die Quelle kann aus einer Datei oder der Zwischenablage kommen. Die Zuordnung bleibt bis zum Schließen von QGIS erhalten.",
    )
    add(
        "这个图层用的是规则标注。这里换字段会丢掉这些规则，所以没有改。",
        "This layer uses rule-based labels. Changing the field here would drop those rules, so nothing was changed.",
        "Esta capa usa etiquetas por reglas. Cambiar el campo aquí eliminaría esas reglas, así que no se ha cambiado nada.",
        "Cette couche utilise un étiquetage par règles. Changer le champ ici supprimerait ces règles, donc rien n’a été modifié.",
        "هذه الطبقة تستخدم تسميات بالقواعد. تغيير الحقل هنا يحذف تلك القواعد، لذلك لم يُغيَّر شيء.",
        "Dieser Layer benutzt regelbasierte Beschriftung. Ein Feldwechsel hier würde diese Regeln verwerfen, daher wurde nichts geändert.",
    )
    add(
        "剪贴板里没有有效几何。请确认复制的是带几何的要素，且「复制要素为」不是「仅属性」。",
        "The clipboard has no usable geometry. Copy features that have geometry, and keep Copy features as set to include WKT rather than attributes only.",
        "El portapapeles no tiene geometría válida. Copie entidades con geometría y deje «Copiar entidades como» con WKT, no solo atributos.",
        "Le presse-papiers n’a pas de géométrie utilisable. Copiez des entités avec géométrie, et gardez « Copier les entités sous » avec WKT, pas seulement les attributs.",
        "لا توجد هندسة صالحة في الحافظة. انسخ معالم لها هندسة، وأبقِ «نسخ المعالم كـ» مع WKT وليس السمات فقط.",
        "Die Zwischenablage enthält keine verwendbare Geometrie. Kopieren Sie Objekte mit Geometrie, und lassen Sie „Objekte kopieren als“ mit WKT, nicht nur Attribute.",
    )
    add(
        "剪贴板里不是 QGIS「复制要素」的内容。请在源工程选中要素后使用「编辑 → 复制要素」，并保持「复制要素为」为默认的带 WKT 属性。",
        "The clipboard is not a QGIS Copy features payload. In the source project, select features and use Edit → Copy features, and keep Copy features as on the default with WKT attributes.",
        "El portapapeles no es una copia de entidades de QGIS. En el proyecto de origen, seleccione entidades y use Editar → Copiar entidades, y deje «Copiar entidades como» en el valor predeterminado con atributos WKT.",
        "Le presse-papiers n’est pas un collage « Copier les entités » de QGIS. Dans le projet source, sélectionnez les entités et utilisez Édition → Copier les entités, en laissant « Copier les entités sous » sur la valeur par défaut avec attributs WKT.",
        "محتوى الحافظة ليس نسخ معالم من QGIS. في المشروع المصدر حدد المعالم واستخدم تحرير → نسخ المعالم، وأبقِ «نسخ المعالم كـ» على الوضع الافتراضي مع سمات WKT.",
        "Die Zwischenablage ist kein QGIS-„Objekte kopieren“. Wählen Sie im Quellprojekt Objekte und verwenden Sie Bearbeiten → Objekte kopieren, und lassen Sie „Objekte kopieren als“ auf dem Standard mit WKT-Attributen.",
    )
    add("从剪贴板加载", "Load from clipboard", "Cargar desde el portapapeles", "Charger depuis le presse-papiers", "تحميل من الحافظة", "Aus Zwischenablage laden")
    add(
        "剪贴板不含坐标系。请指定源图层的坐标系。\n默认使用当前工程坐标系；与源图层不一致时改成源图层的坐标系，否则自动重投影会偏。",
        "The clipboard has no CRS. Set the source layer’s CRS.\nThe project CRS is used by default. If it differs from the source layer, change it, or automatic reprojection will be offset.",
        "El portapapeles no trae sistema de coordenadas. Indique el de la capa de origen.\nPor defecto se usa el del proyecto. Si no coincide con la capa de origen, cámbielo; si no, la reproyección automática se desplazará.",
        "Le presse-papiers n’a pas de SCR. Indiquez celui de la couche source.\nLe SCR du projet est proposé. S’il diffère de la couche source, changez-le, sinon la reprojection automatique sera décalée.",
        "الحافظة بلا نظام إحداثيات. حدد نظام طبقة المصدر.\nيُستخدم نظام المشروع افتراضيًا. إذا اختلف عن طبقة المصدر فغيّره، وإلا انحرف الإسقاط التلقائي.",
        "Die Zwischenablage enthält kein KBS. Geben Sie das KBS des Quelllayers an.\nVorgabe ist das Projekt-KBS. Weicht es vom Quelllayer ab, ändern Sie es, sonst versetzt die automatische Umprojektion.",
    )
    add(
        "剪贴板里的几何无法识别。请用「编辑 → 复制要素」重新复制。",
        "The clipboard geometry could not be read. Copy the features again with Edit → Copy features.",
        "No se pudo leer la geometría del portapapeles. Vuelva a copiar con Editar → Copiar entidades.",
        "La géométrie du presse-papiers est illisible. Copiez à nouveau avec Édition → Copier les entités.",
        "تعذّر قراءة هندسة الحافظة. أعد النسخ عبر تحرير → نسخ المعالم.",
        "Die Geometrie in der Zwischenablage ist nicht lesbar. Kopieren Sie erneut mit Bearbeiten → Objekte kopieren.",
    )
    add("剪贴板要素", "Clipboard features", "Entidades del portapapeles", "Entités du presse-papiers", "معالم الحافظة", "Zwischenablage-Objekte")
    add(
        "剪贴板是空的。请先在源工程里选中要素，再使用「复制要素」。",
        "The clipboard is empty. Select features in the source project, then use Copy features.",
        "El portapapeles está vacío. Seleccione entidades en el proyecto de origen y use Copiar entidades.",
        "Le presse-papiers est vide. Sélectionnez des entités dans le projet source, puis utilisez Copier les entités.",
        "الحافظة فارغة. حدد المعالم في المشروع المصدر ثم استخدم نسخ المعالم.",
        "Die Zwischenablage ist leer. Wählen Sie im Quellprojekt Objekte aus und verwenden Sie Objekte kopieren.",
    )
    add(
        "剪贴板里只有属性、没有几何。请把 QGIS「设置 → 选项 → 数据源 → 复制要素为」保持为默认的带 WKT 属性，然后重新复制。",
        "The clipboard has attributes but no geometry. In QGIS Settings → Options → Data Sources, keep Copy features as on the default with WKT attributes, then copy again.",
        "El portapapeles solo tiene atributos, sin geometría. En QGIS, Configuración → Opciones → Fuentes de datos, deje «Copiar entidades como» en el valor predeterminado con atributos WKT y vuelva a copiar.",
        "Le presse-papiers n’a que des attributs, sans géométrie. Dans QGIS, Préférences → Options → Sources de données, laissez « Copier les entités sous » sur la valeur par défaut avec attributs WKT, puis copiez à nouveau.",
        "الحافظة فيها سمات بلا هندسة. في QGIS الإعدادات → الخيارات → مصادر البيانات أبقِ «نسخ المعالم كـ» على الافتراضي مع سمات WKT ثم أعد النسخ.",
        "Die Zwischenablage enthält nur Attribute, keine Geometrie. Unter QGIS Einstellungen → Optionen → Datenquellen „Objekte kopieren als“ auf dem Standard mit WKT-Attributen lassen und erneut kopieren.",
    )
    add(
        "无法读取剪贴板中的 GeoJSON。请改用默认的「带 WKT 的属性」再复制一次。",
        "The GeoJSON on the clipboard could not be read. Copy again with the default “attributes with WKT”.",
        "No se pudo leer el GeoJSON del portapapeles. Vuelva a copiar con el valor predeterminado «atributos con WKT».",
        "Le GeoJSON du presse-papiers est illisible. Copiez à nouveau avec la valeur par défaut « attributs avec WKT ».",
        "تعذّر قراءة GeoJSON في الحافظة. أعد النسخ بالوضع الافتراضي «سمات مع WKT».",
        "Das GeoJSON in der Zwischenablage ist nicht lesbar. Kopieren Sie erneut mit der Vorgabe „Attribute mit WKT“.",
    )
    add(
        "剪贴板里的几何类型无法建成图层。",
        "The clipboard geometry type cannot be turned into a layer.",
        "El tipo de geometría del portapapeles no puede convertirse en una capa.",
        "Le type de géométrie du presse-papiers ne peut pas devenir une couche.",
        "لا يمكن تحويل نوع هندسة الحافظة إلى طبقة.",
        "Der Geometrietyp in der Zwischenablage lässt sich nicht als Layer anlegen.",
    )
    add("无法创建临时图层。", "The temporary layer could not be created.", "No se pudo crear la capa temporal.", "La couche temporaire n’a pas pu être créée.", "تعذّر إنشاء الطبقة المؤقتة.", "Der temporäre Layer konnte nicht erstellt werden.")
    add("写入临时图层失败。", "Writing the temporary layer failed.", "No se pudo escribir la capa temporal.", "L’écriture de la couche temporaire a échoué.", "فشل الكتابة في الطبقة المؤقتة.", "Schreiben in den temporären Layer ist fehlgeschlagen.")
    add("已指定", "Set", "Indicado", "Indiqué", "محدد", "Angegeben")
    add("字段%d", "Field %d", "Campo %d", "Champ %d", "حقل %d", "Feld %d")
    add(
        "剪贴板里没有要素。请先在源工程里选中要复制的要素。",
        "The clipboard has no features. Select the features to copy in the source project first.",
        "El portapapeles no tiene entidades. Seleccione primero en el proyecto de origen las entidades que quiere copiar.",
        "Le presse-papiers n’a pas d’entités. Sélectionnez d’abord dans le projet source les entités à copier.",
        "لا توجد معالم في الحافظة. حدد أولًا في المشروع المصدر المعالم المراد نسخها.",
        "Die Zwischenablage enthält keine Objekte. Wählen Sie zuerst im Quellprojekt die zu kopierenden Objekte.",
    )
    add("请先选择源图层和目标图层。", "Choose a source layer and a target layer first.", "Elija primero una capa de origen y una de destino.", "Choisissez d’abord une couche source et une couche cible.", "اختر أولًا طبقة المصدر وطبقة الهدف.", "Wählen Sie zuerst einen Quell- und einen Ziellayer.")
    add("源图层与目标图层不能相同。", "The source layer and the target layer must be different.", "La capa de origen y la de destino no pueden ser la misma.", "La couche source et la couche cible doivent être différentes.", "يجب أن تختلف طبقة المصدر عن طبقة الهدف.", "Quelllayer und Ziellayer dürfen nicht derselbe Layer sein.")
    add("源图层没有可复制的要素。", "The source layer has no features to copy.", "La capa de origen no tiene entidades para copiar.", "La couche source n’a pas d’entités à copier.", "طبقة المصدر بلا معالم للنسخ.", "Der Quelllayer hat keine Objekte zum Kopieren.")
    add("没有有效几何的要素可复制。", "No feature with usable geometry can be copied.", "No hay entidades con geometría válida para copiar.", "Aucune entité à géométrie utilisable ne peut être copiée.", "لا توجد معالم بهندسة صالحة للنسخ.", "Kein Objekt mit verwendbarer Geometrie kann kopiert werden.")
    add("写入目标图层失败，已回滚。", "Writing to the target layer failed. The change was rolled back.", "Falló la escritura en la capa de destino. Se deshizo el cambio.", "L’écriture dans la couche cible a échoué. La modification a été annulée.", "فشلت الكتابة في طبقة الهدف. تم التراجع عن التغيير.", "Schreiben in den Ziellayer ist fehlgeschlagen. Die Änderung wurde zurückgenommen.")
    add("几何类型不兼容：源=%s，目标=%s。", "Geometry types do not match: source=%s, target=%s.", "Los tipos de geometría no coinciden: origen=%s, destino=%s.", "Les types de géométrie ne correspondent pas : source=%s, cible=%s.", "أنواع الهندسة غير متوافقة: المصدر=%s، الهدف=%s.", "Geometrietypen passen nicht: Quelle=%s, Ziel=%s.")
    add("源图层没有选中的要素。", "The source layer has no selected features.", "La capa de origen no tiene entidades seleccionadas.", "La couche source n’a pas d’entités sélectionnées.", "لا توجد معالم محددة في طبقة المصدر.", "Der Quelllayer hat keine ausgewählten Objekte.")
    add("无法开启目标图层编辑。请检查图层是否只读。", "The target layer could not be put into edit mode. Check whether it is read-only.", "No se pudo abrir la edición de la capa de destino. Compruebe si es de solo lectura.", "Impossible de passer la couche cible en édition. Vérifiez si elle est en lecture seule.", "تعذّر فتح تحرير طبقة الهدف. تحقق إن كانت للقراءة فقط.", "Der Ziellayer konnte nicht in den Bearbeitungsmodus. Prüfen Sie, ob er schreibgeschützt ist.")
    add("图层 %d", "Layer %d", "Capa %d", "Couche %d", "طبقة %d", "Layer %d")
    add("无法读取图层「%s」。最后尝试：%s", "Could not read layer “%s”. Last attempt: %s", "No se pudo leer la capa «%s». Último intento: %s", "Impossible de lire la couche « %s ». Dernier essai : %s", "تعذّر قراءة الطبقة «%s». آخر محاولة: %s", "Layer „%s“ konnte nicht gelesen werden. Letzter Versuch: %s")
    add("矢量文件", "Vector files", "Archivos vectoriales", "Fichiers vectoriels", "ملفات متجهة", "Vektordateien")
    add("文件不存在：%s", "File not found: %s", "El archivo no existe: %s", "Fichier introuvable : %s", "الملف غير موجود: %s", "Datei nicht gefunden: %s")
    add("字段映射复制", "Field mapping copy", "Copia con mapeo de campos", "Copie par correspondance de champs", "نسخ بمطابقة الحقول", "Kopieren mit Feldzuordnung")
    add("字段映射", "Field mapping", "Mapeo de campos", "Correspondance de champs", "مطابقة الحقول", "Feldzuordnung")
    add("（不映射）", "(Do not map)", "(No mapear)", "(Ne pas mapper)", "(بدون مطابقة)", "(Nicht zuordnen)")
    add("全部-文件加载", "All — from file", "Todo — desde archivo", "Tout — depuis le fichier", "الكل — من ملف", "Alle — aus Datei")
    add("选择要加载的图层", "Choose layers to load", "Elija las capas que quiere cargar", "Choisissez les couches à charger", "اختر الطبقات المراد تحميلها", "Zu ladende Layer wählen")
    add("图层选择", "Layers", "Capas", "Couches", "الطبقات", "Layer")
    add("源图层", "Source layer", "Capa de origen", "Couche source", "طبقة المصدر", "Quelllayer")
    add("目标图层", "Target layer", "Capa de destino", "Couche cible", "طبقة الهدف", "Ziellayer")
    add("从文件加载…", "Load from file…", "Cargar desde archivo…", "Charger depuis un fichier…", "تحميل من ملف…", "Aus Datei laden…")
    add(
        "读取另一 QGIS 里「复制要素」放到剪贴板的内容，生成临时图层作为源。只包含当时选中的要素；坐标系在加载时指定。",
        "Read features copied in another QGIS and make a temporary source layer. Only the features selected at copy time are included. You set the CRS when loading.",
        "Lee lo que otro QGIS puso en el portapapeles con Copiar entidades y crea una capa temporal de origen. Solo incluye las entidades seleccionadas entonces. El sistema de coordenadas se indica al cargar.",
        "Lit ce qu’un autre QGIS a copié avec Copier les entités et crée une couche source temporaire. Seules les entités alors sélectionnées sont incluses. Le SCR est choisi au chargement.",
        "يقرأ ما نسخه QGIS آخر عبر نسخ المعالم وينشئ طبقة مصدر مؤقتة. يشمل فقط المعالم التي كانت محددة حين النسخ. يُحدد نظام الإحداثيات عند التحميل.",
        "Liest, was ein anderes QGIS mit Objekte kopieren in die Zwischenablage gelegt hat, und erzeugt einen temporären Quelllayer. Enthalten sind nur die damals gewählten Objekte. Das KBS wird beim Laden angegeben.",
    )
    add("模糊匹配", "Fuzzy match", "Coincidencia aproximada", "Correspondance approximative", "مطابقة تقريبية", "Unscharfe Zuordnung")
    add(
        "用于「按名称自动匹配」：去掉空格或下划线后仍唯一，或一方名称包含另一方且只能唯一配对时才自动填入。",
        "Used by Match by name: a pair is filled only when it stays unique after removing spaces or underscores, or when one name contains the other and the pair is unique.",
        "Lo usa «Emparejar por nombre»: solo se rellena si sigue siendo único al quitar espacios o guiones bajos, o si un nombre contiene al otro y el par es único.",
        "Utilisé par « Apparier par nom » : une paire n’est remplie que si elle reste unique après suppression des espaces ou des soulignés, ou si un nom contient l’autre et que la paire est unique.",
        "يُستخدم مع «مطابقة بالاسم»: لا تُملأ الزوج إلا إذا بقي فريدًا بعد حذف المسافات أو الشرطات السفلية، أو إذا احتوى اسم الآخر وكان الزوج فريدًا.",
        "Gilt für „Nach Name zuordnen“: Ein Paar wird nur gefüllt, wenn es nach Entfernen von Leerzeichen oder Unterstrichen eindeutig bleibt, oder wenn ein Name den anderen enthält und das Paar eindeutig ist.",
    )
    add("隐藏已匹配源字段", "Hide matched source fields", "Ocultar campos de origen ya emparejados", "Masquer les champs source déjà appariés", "إخفاء حقول المصدر المطابقة", "Bereits zugeordnete Quellfelder ausblenden")
    add(
        "开启时，已经配给某一目标字段的源字段不再出现在其它行。关闭后可以把同一源字段配给多个目标字段，重复项会标红。",
        "When on, a source field already used by one target field is hidden from the other rows. When off, the same source field can feed several target fields, and repeats are shown in red.",
        "Activado: un campo de origen ya usado por un campo de destino no aparece en las demás filas. Desactivado: el mismo campo de origen puede ir a varios campos de destino, y las repeticiones se marcan en rojo.",
        "Activé : un champ source déjà utilisé par un champ cible disparaît des autres lignes. Désactivé : le même champ source peut alimenter plusieurs champs cibles, et les répétitions s’affichent en rouge.",
        "عند التفعيل، حقل المصدر المستخدم لهدف لا يظهر في الصفوف الأخرى. عند الإيقاف يمكن استخدام حقل المصدر نفسه لعدة أهداف، وتُعرض التكرارات بالأحمر.",
        "Eingeschaltet: Ein Quellfeld, das schon einem Zielfeld zugeordnet ist, erscheint nicht in den anderen Zeilen. Ausgeschaltet: Dasselbe Quellfeld kann mehrere Zielfelder speisen, Wiederholungen werden rot markiert.",
    )
    add("按名称自动匹配", "Match by name", "Emparejar por nombre", "Apparier par nom", "مطابقة بالاسم", "Nach Name zuordnen")
    add("清空映射", "Clear mapping", "Vaciar correspondencia", "Effacer la correspondance", "مسح المطابقة", "Zuordnung leeren")
    add("刷新图层列表", "Refresh layer list", "Actualizar lista de capas", "Actualiser la liste des couches", "تحديث قائمة الطبقات", "Layerliste aktualisieren")
    add("开始复制", "Copy", "Copiar", "Copier", "بدء النسخ", "Kopieren")
    add("复制选项", "Copy options", "Opciones de copia", "Options de copie", "خيارات النسخ", "Kopieroptionen")
    add("仅复制源图层中选中的要素", "Copy only selected features from the source layer", "Copiar solo las entidades seleccionadas de la capa de origen", "Copier seulement les entités sélectionnées de la couche source", "نسخ المعالم المحددة فقط من طبقة المصدر", "Nur die ausgewählten Objekte des Quelllayers kopieren")
    add("坐标系不同时自动重投影到目标图层", "Reproject to the target layer when the CRS differs", "Reproyectar a la capa de destino si el sistema de coordenadas es distinto", "Reprojeter vers la couche cible si le SCR diffère", "إعادة الإسقاط إلى طبقة الهدف عند اختلاف نظام الإحداثيات", "Bei abweichendem KBS automatisch in den Ziellayer umprojizieren")
    add("选择矢量文件", "Choose a vector file", "Elija un archivo vectorial", "Choisissez un fichier vectoriel", "اختر ملفًا متجهًا", "Vektordatei wählen")
    add("已加载 %d 个图层。", "Loaded %d layer(s).", "Se cargaron %d capas.", "%d couche(s) chargée(s).", "تم تحميل %d طبقة.", "%d Layer geladen.")
    add("仅点", "Points only", "Solo puntos", "Points seulement", "نقاط فقط", "Nur Punkte")
    add("仅线", "Lines only", "Solo líneas", "Lignes seulement", "خطوط فقط", "Nur Linien")
    add("仅面", "Polygons only", "Solo polígonos", "Polygones seulement", "مضلعات فقط", "Nur Flächen")
    add("仅点-文件加载", "Points only — from file", "Solo puntos — desde archivo", "Points seulement — depuis le fichier", "نقاط فقط — من ملف", "Nur Punkte — aus Datei")
    add("仅线-文件加载", "Lines only — from file", "Solo líneas — desde archivo", "Lignes seulement — depuis le fichier", "خطوط فقط — من ملف", "Nur Linien — aus Datei")
    add("仅面-文件加载", "Polygons only — from file", "Solo polígonos — desde archivo", "Polygones seulement — depuis le fichier", "مضلعات فقط — من ملف", "Nur Flächen — aus Datei")
    add(
        "文件包含多个图层，请勾选要加载的图层：",
        "This file contains several layers. Check the ones to load:",
        "El archivo contiene varias capas. Marque las que quiere cargar:",
        "Ce fichier contient plusieurs couches. Cochez celles à charger :",
        "يحتوي الملف على عدة طبقات. حدد ما تريد تحميله:",
        "Die Datei enthält mehrere Layer. Haken Sie die zu ladenden an:",
    )
    add("请至少勾选一个图层。", "Check at least one layer.", "Marque al menos una capa.", "Cochez au moins une couche.", "حدد طبقة واحدة على الأقل.", "Haken Sie mindestens einen Layer an.")
    add("目标字段", "Target field", "Campo de destino", "Champ cible", "حقل الهدف", "Zielfeld")
    add("目标类型", "Target type", "Tipo de destino", "Type cible", "نوع الهدف", "Zieltyp")
    add("目标别名", "Target alias", "Alias de destino", "Alias cible", "اسم الهدف المستعار", "Zielalias")
    add("源字段", "Source field", "Campo de origen", "Champ source", "حقل المصدر", "Quellfeld")
    add("未匹配源字段：请先选择源图层", "Unmatched source fields: choose a source layer first", "Campos de origen sin emparejar: elija primero una capa de origen", "Champs source non appariés : choisissez d’abord une couche source", "حقول مصدر بلا مطابقة: اختر أولًا طبقة المصدر", "Nicht zugeordnete Quellfelder: zuerst einen Quelllayer wählen")
    add("无法读取该文件，或文件里没有矢量图层。", "The file could not be read, or it has no vector layers.", "No se pudo leer el archivo, o no contiene capas vectoriales.", "Impossible de lire le fichier, ou il ne contient pas de couches vectorielles.", "تعذّر قراءة الملف، أو لا يحتوي على طبقات متجهة.", "Die Datei konnte nicht gelesen werden, oder sie enthält keine Vektorlayer.")
    add("请指定有效的坐标系。", "Choose a valid CRS.", "Indique un sistema de coordenadas válido.", "Indiquez un SCR valide.", "حدد نظام إحداثيات صالحًا.", "Geben Sie ein gültiges KBS an.")
    add("已从剪贴板加载 %d 条要素到「%s」。", "Loaded %d feature(s) from the clipboard into “%s”.", "Se cargaron %d entidades del portapapeles en «%s».", "%d entité(s) du presse-papiers chargée(s) dans « %s ».", "تم تحميل %d معلمًا من الحافظة إلى «%s».", "%d Objekt(e) aus der Zwischenablage in „%s“ geladen.")
    add("坐标系：%s。该临时图层已作为源图层。", "CRS: %s. This temporary layer is now the source.", "Sistema de coordenadas: %s. Esta capa temporal es ahora el origen.", "SCR : %s. Cette couche temporaire est maintenant la source.", "نظام الإحداثيات: %s. هذه الطبقة المؤقتة هي المصدر الآن.", "KBS: %s. Dieser temporäre Layer ist jetzt die Quelle.")
    add(
        "已写入 %d 条，跳过 %d 条。目标图层本来就在编辑，请自行保存。",
        "Wrote %d feature(s), skipped %d. The target layer was already being edited; save it yourself.",
        "Se escribieron %d entidades y se omitieron %d. La capa de destino ya estaba en edición; guárdela usted.",
        "%d entité(s) écrite(s), %d ignorée(s). La couche cible était déjà en édition ; enregistrez-la vous-même.",
        "كُتب %d وتُرك %d. كانت طبقة الهدف في وضع التحرير؛ احفظها بنفسك.",
        "%d geschrieben, %d übersprungen. Der Ziellayer war schon in Bearbeitung; speichern Sie ihn selbst.",
    )
    add("已写入 %d 条，跳过 %d 条。", "Wrote %d feature(s), skipped %d.", "Se escribieron %d entidades y se omitieron %d.", "%d entité(s) écrite(s), %d ignorée(s).", "كُتب %d وتُرك %d.", "%d geschrieben, %d übersprungen.")
    add("未匹配源字段：无", "Unmatched source fields: none", "Campos de origen sin emparejar: ninguno", "Champs source non appariés : aucun", "حقول مصدر بلا مطابقة: لا يوجد", "Nicht zugeordnete Quellfelder: keine")
    add("重复使用源字段（%d）：%s", "Source fields used more than once (%d): %s", "Campos de origen usados más de una vez (%d): %s", "Champs source utilisés plusieurs fois (%d) : %s", "حقول مصدر مكررة (%d): %s", "Mehrfach verwendete Quellfelder (%d): %s")
    add("无法从剪贴板创建图层。", "A layer could not be created from the clipboard.", "No se pudo crear una capa desde el portapapeles.", "Impossible de créer une couche depuis le presse-papiers.", "تعذّر إنشاء طبقة من الحافظة.", "Aus der Zwischenablage konnte kein Layer erstellt werden.")
    add("跳过空几何 %d 条。", "Skipped %d empty geometries.", "Se omitieron %d geometrías vacías.", "%d géométries vides ignorées.", "تُرك %d بهندسة فارغة.", "%d leere Geometrien übersprungen.")
    add("跳过无法识别的几何 %d 条。", "Skipped %d unreadable geometries.", "Se omitieron %d geometrías no reconocidas.", "%d géométries illisibles ignorées.", "تُرك %d بهندسة غير مقروءة.", "%d unlesbare Geometrien übersprungen.")
    add("跳过几何类型不同的要素 %d 条。", "Skipped %d features with a different geometry type.", "Se omitieron %d entidades de otro tipo de geometría.", "%d entités d’un autre type de géométrie ignorées.", "تُرك %d معلمًا بنوع هندسة مختلف.", "%d Objekte mit anderem Geometrietyp übersprungen.")
    add("源与目标几何类型不同，仍要继续吗？", "Source and target geometry types differ. Continue anyway?", "El origen y el destino tienen geometrías distintas. ¿Continuar?", "Les géométries source et cible diffèrent. Continuer ?", "نوع هندسة المصدر يختلف عن الهدف. هل تتابع؟", "Quell- und Zielgeometrie unterscheiden sich. Trotzdem fortfahren?")
    add("未配置字段映射，将只复制几何。是否继续？", "No field mapping is set, so only geometry will be copied. Continue?", "No hay correspondencia de campos: solo se copiará la geometría. ¿Continuar?", "Aucune correspondance de champs : seule la géométrie sera copiée. Continuer ?", "لا توجد مطابقة حقول، لذا ستُنسخ الهندسة فقط. هل تتابع؟", "Keine Feldzuordnung: Es wird nur die Geometrie kopiert. Fortfahren?")
    add("源字段「%s」已被 %d 个目标字段使用", "Source field “%s” is used by %d target fields", "El campo de origen «%s» lo usan %d campos de destino", "Le champ source « %s » est utilisé par %d champs cibles", "حقل المصدر «%s» مستخدم في %d حقول هدف", "Quellfeld „%s“ wird von %d Zielfeldern verwendet")
    add("未匹配源字段（%d）：%s", "Unmatched source fields (%d): %s", "Campos de origen sin emparejar (%d): %s", "Champs source non appariés (%d) : %s", "حقول مصدر بلا مطابقة (%d): %s", "Nicht zugeordnete Quellfelder (%d): %s")
    add("无法读取图层「%s」。", "Could not read layer “%s”.", "No se pudo leer la capa «%s».", "Impossible de lire la couche « %s ».", "تعذّر قراءة الطبقة «%s».", "Layer „%s“ konnte nicht gelesen werden.")
    add(
        "目标图层正在编辑。请先保存并关闭编辑，再复制。",
        "The target layer is being edited. Save and stop editing, then copy.",
        "La capa de destino está en edición. Guárdela, cierre la edición y vuelva a copiar.",
        "La couche cible est en cours d’édition. Enregistrez, quittez l’édition, puis copiez.",
        "طبقة الهدف قيد التحرير. احفظ وأوقف التحرير ثم انسخ.",
        "Der Ziellayer wird bearbeitet. Speichern Sie, beenden Sie die Bearbeitung und kopieren Sie dann.",
    )
    add(
        "写入目标图层失败。",
        "Writing to the target layer failed.",
        "Falló la escritura en la capa de destino.",
        "L’écriture dans la couche cible a échoué.",
        "فشلت الكتابة في طبقة الهدف.",
        "Schreiben in den Ziellayer ist fehlgeschlagen.",
    )
    add(
        "无法写入目标图层。请检查图层是否只读。",
        "The target layer could not be written. Check whether it is read-only.",
        "No se pudo escribir en la capa de destino. Compruebe si es de solo lectura.",
        "Impossible d’écrire dans la couche cible. Vérifiez si elle est en lecture seule.",
        "تعذّرت الكتابة في طبقة الهدف. تحقق إن كانت للقراءة فقط.",
        "In den Ziellayer konnte nicht geschrieben werden. Prüfen Sie, ob er schreibgeschützt ist.",
    )
    return rows


_ROWS = _rows()
EN = {item[0]: item[1] for item in _ROWS}
ES = {item[0]: item[2] for item in _ROWS}
FR = {item[0]: item[3] for item in _ROWS}
AR = {item[0]: item[4] for item in _ROWS}
DE = {item[0]: item[5] for item in _ROWS}
