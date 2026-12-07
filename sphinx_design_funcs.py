"""مولّد تلقائياً — مكتبة sphinx_design لـ APL.

مكتبة sphinx_design للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_design، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_DESIGN_FUNCS = {
    "سفينكس_ديسيجن_إعداد_جلب_سد_إعداد": "sphinx_design.config.get_sd_config",
    "سفينكس_ديسيجن_إعداد_سد_إعداد": "sphinx_design.config.SdConfig",
    "سفينكس_ديسيجن_إعداد_سد_إعداد_فروم_سفينكس": "sphinx_design.config.SdConfig.from_sphinx",
    "سفينكس_ديسيجن_إعداد_سيتوب_سد_إعداد": "sphinx_design.config.setup_sd_config",
    "سفينكس_ديسيجن_إعداد_فاليدات_فونتاويسوم_لاتيكس": "sphinx_design.config.validate_fontawesome_latex",
    "سفينكس_ديسيجن_إعداد_فاليدات_فيلد": "sphinx_design.config.validate_field",
    "سفينكس_ديسيجن_إعداد_فاليدات_فيلدس": "sphinx_design.config.validate_fields",
    "سفينكس_ديسيجن_إعداد_فاليدات_كوستوم_ديريكتيف": "sphinx_design.config.validate_custom_directive",
    "سفينكس_ديسيجن_إعداد_فاليدات_كوستوم_ديريكتيفيس": "sphinx_design.config.validate_custom_directives",
    "سفينكس_ديسيجن_إعداد_فاليداتور_نوع": "sphinx_design.config.ValidatorType",
    "سفينكس_ديسيجن_إعداد_واحد_من": "sphinx_design.config.one_of",
    "سفينكس_ديسيجن_إعداد_ينستانك_من": "sphinx_design.config.instance_of",
    "سفينكس_ديسيجن_ارتيكل_معلومات_ارتيكل_معلومات_ديريكتيف": "sphinx_design.article_info.ArticleInfoDirective",
    "سفينكس_ديسيجن_ارتيكل_معلومات_ارتيكل_معلومات_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.article_info.ArticleInfoDirective.run_with_defaults",
    "سفينكس_ديسيجن_ارتيكل_معلومات_سيتوب_ارتيكل_معلومات": "sphinx_design.article_info.setup_article_info",
    "سفينكس_ديسيجن_اسيد_اسيد_ديريكتيف": "sphinx_design.aside.AsideDirective",
    "سفينكس_ديسيجن_اسيد_اسيد_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.aside.AsideDirective.run_with_defaults",
    "سفينكس_ديسيجن_اسيد_اسيد_مين": "sphinx_design.aside.aside_main",
    "سفينكس_ديسيجن_اسيد_اسيد_هتمل_ترانسفورم": "sphinx_design.aside.AsideHtmlTransform",
    "سفينكس_ديسيجن_اسيد_اسيد_هتمل_ترانسفورم_شغّل": "sphinx_design.aside.AsideHtmlTransform.run",
    "سفينكس_ديسيجن_اسيد_ديبارت_اسيد_مين": "sphinx_design.aside.depart_aside_main",
    "سفينكس_ديسيجن_اسيد_سيتوب_اسيد": "sphinx_design.aside.setup_aside",
    "سفينكس_ديسيجن_اسيد_فيسيت_اسيد_مين": "sphinx_design.aside.visit_aside_main",
    "سفينكس_ديسيجن_اكورديون_اكورديون_ديريكتيف": "sphinx_design.accordion.AccordionDirective",
    "سفينكس_ديسيجن_اكورديون_اكورديون_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.accordion.AccordionDirective.run_with_defaults",
    "سفينكس_ديسيجن_اكورديون_سيتوب_اكورديون": "sphinx_design.accordion.setup_accordion",
    "سفينكس_ديسيجن_بادجيس_بوتونس_X_ريف_بادج_رول": "sphinx_design.badges_buttons.XRefBadgeRole",
    "سفينكس_ديسيجن_بادجيس_بوتونس_X_ريف_بادج_رول_شغّل": "sphinx_design.badges_buttons.XRefBadgeRole.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_إنشاء_بدج_كلاسيس": "sphinx_design.badges_buttons.create_bdg_classes",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_رول": "sphinx_design.badges_buttons.BadgeRole",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_رول_شغّل": "sphinx_design.badges_buttons.BadgeRole.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_ريف_تولتيب_جرافت": "sphinx_design.badges_buttons.BadgeRefTooltipGraft",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_ريف_تولتيب_جرافت_شغّل": "sphinx_design.badges_buttons.BadgeRefTooltipGraft.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_ريف_تولتيب_ستاش": "sphinx_design.badges_buttons.BadgeRefTooltipStash",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بادج_ريف_تولتيب_ستاش_شغّل": "sphinx_design.badges_buttons.BadgeRefTooltipStash.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_ديريكتيف": "sphinx_design.badges_buttons.ButtonRefDirective",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_ديريكتيف_إنشاء_ريف_نود": "sphinx_design.badges_buttons.ButtonRefDirective.create_ref_node",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_ديريكتيف_جلب_تارجيت": "sphinx_design.badges_buttons.ButtonRefDirective.get_target",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_كونتينت_جرافت": "sphinx_design.badges_buttons.ButtonRefContentGraft",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_كونتينت_جرافت_شغّل": "sphinx_design.badges_buttons.ButtonRefContentGraft.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_كونتينت_ستاش": "sphinx_design.badges_buttons.ButtonRefContentStash",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_ريف_كونتينت_ستاش_شغّل": "sphinx_design.badges_buttons.ButtonRefContentStash.run",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_لينك_ديريكتيف": "sphinx_design.badges_buttons.ButtonLinkDirective",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_لينك_ديريكتيف_إنشاء_ريف_نود": "sphinx_design.badges_buttons.ButtonLinkDirective.create_ref_node",
    "سفينكس_ديسيجن_بادجيس_بوتونس_بوتون_لينك_ديريكتيف_جلب_تارجيت": "sphinx_design.badges_buttons.ButtonLinkDirective.get_target",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ديبارت_سد_بادج_هتمل": "sphinx_design.badges_buttons.depart_sd_badge_html",
    "سفينكس_ديسيجن_بادجيس_بوتونس_سد_بادج": "sphinx_design.badges_buttons.sd_badge",
    "سفينكس_ديسيجن_بادجيس_بوتونس_سد_سطر_بريك": "sphinx_design.badges_buttons.sd_line_break",
    "سفينكس_ديسيجن_بادجيس_بوتونس_سيتوب_بادجيس_اند_بوتونس": "sphinx_design.badges_buttons.setup_badges_and_buttons",
    "سفينكس_ديسيجن_بادجيس_بوتونس_فيسيت_سد_بادج_هتمل": "sphinx_design.badges_buttons.visit_sd_badge_html",
    "سفينكس_ديسيجن_بادجيس_بوتونس_فيسيت_سد_سطر_بريك_لاتيكس": "sphinx_design.badges_buttons.visit_sd_line_break_latex",
    "سفينكس_ديسيجن_بادجيس_بوتونس_فيسيت_سد_سطر_بريك_هتمل": "sphinx_design.badges_buttons.visit_sd_line_break_html",
    "سفينكس_ديسيجن_بادجيس_بوتونس_قسّم_تولتيب": "sphinx_design.badges_buttons.split_tooltip",
    "سفينكس_ديسيجن_بادجيس_بوتونس_لينك_بادج_رول": "sphinx_design.badges_buttons.LinkBadgeRole",
    "سفينكس_ديسيجن_بادجيس_بوتونس_لينك_بادج_رول_شغّل": "sphinx_design.badges_buttons.LinkBadgeRole.run",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_ديريكتيف": "sphinx_design.tabs.TabSetDirective",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.tabs.TabSetDirective.run_with_defaults",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_كود_ديريكتيف": "sphinx_design.tabs.TabSetCodeDirective",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_كود_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.tabs.TabSetCodeDirective.run_with_defaults",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_هتمل_ترانسفورم": "sphinx_design.tabs.TabSetHtmlTransform",
    "سفينكس_ديسيجن_تابس_تاب_ضبط_هتمل_ترانسفورم_شغّل": "sphinx_design.tabs.TabSetHtmlTransform.run",
    "سفينكس_ديسيجن_تابس_تاب_عنصر_ديريكتيف": "sphinx_design.tabs.TabItemDirective",
    "سفينكس_ديسيجن_تابس_تاب_عنصر_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.tabs.TabItemDirective.run_with_defaults",
    "سفينكس_ديسيجن_تابس_ديبارت_تاب_لابيل": "sphinx_design.tabs.depart_tab_label",
    "سفينكس_ديسيجن_تابس_ديبارت_تاب_ينبوت": "sphinx_design.tabs.depart_tab_input",
    "سفينكس_ديسيجن_تابس_سد_تاب_لابيل": "sphinx_design.tabs.sd_tab_label",
    "سفينكس_ديسيجن_تابس_سد_تاب_ينبوت": "sphinx_design.tabs.sd_tab_input",
    "سفينكس_ديسيجن_تابس_سيتوب_تابس": "sphinx_design.tabs.setup_tabs",
    "سفينكس_ديسيجن_تابس_فيسيت_تاب_لابيل": "sphinx_design.tabs.visit_tab_label",
    "سفينكس_ديسيجن_تابس_فيسيت_تاب_ينبوت": "sphinx_design.tabs.visit_tab_input",
    "سفينكس_ديسيجن_تابس_ورينتاتيون_كلاسيس": "sphinx_design.tabs.orientation_classes",
    "سفينكس_ديسيجن_جريدس_جريد_ديريكتيف": "sphinx_design.grids.GridDirective",
    "سفينكس_ديسيجن_جريدس_جريد_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.grids.GridDirective.run_with_defaults",
    "سفينكس_ديسيجن_جريدس_جريد_عنصر_ديريكتيف": "sphinx_design.grids.GridItemDirective",
    "سفينكس_ديسيجن_جريدس_جريد_عنصر_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.grids.GridItemDirective.run_with_defaults",
    "سفينكس_ديسيجن_جريدس_جريد_عنصر_كارد_ديريكتيف": "sphinx_design.grids.GridItemCardDirective",
    "سفينكس_ديسيجن_جريدس_جريد_عنصر_كارد_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.grids.GridItemCardDirective.run_with_defaults",
    "سفينكس_ديسيجن_جريدس_جوتير_خيار": "sphinx_design.grids.gutter_option",
    "سفينكس_ديسيجن_جريدس_رو_كولومنس_خيار": "sphinx_design.grids.row_columns_option",
    "سفينكس_ديسيجن_جريدس_سيتوب_جريدس": "sphinx_design.grids.setup_grids",
    "سفينكس_ديسيجن_جريدس_عنصر_كولومنس_خيار": "sphinx_design.grids.item_columns_option",
    "سفينكس_ديسيجن_دروبدون_دروبدون_تيتل": "sphinx_design.dropdown.dropdown_title",
    "سفينكس_ديسيجن_دروبدون_دروبدون_ديريكتيف": "sphinx_design.dropdown.DropdownDirective",
    "سفينكس_ديسيجن_دروبدون_دروبدون_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.dropdown.DropdownDirective.run_with_defaults",
    "سفينكس_ديسيجن_دروبدون_دروبدون_مين": "sphinx_design.dropdown.dropdown_main",
    "سفينكس_ديسيجن_دروبدون_دروبدون_هتمل_ترانسفورم": "sphinx_design.dropdown.DropdownHtmlTransform",
    "سفينكس_ديسيجن_دروبدون_دروبدون_هتمل_ترانسفورم_شغّل": "sphinx_design.dropdown.DropdownHtmlTransform.run",
    "سفينكس_ديسيجن_دروبدون_ديبارت_دروبدون_تيتل": "sphinx_design.dropdown.depart_dropdown_title",
    "سفينكس_ديسيجن_دروبدون_ديبارت_دروبدون_مين": "sphinx_design.dropdown.depart_dropdown_main",
    "سفينكس_ديسيجن_دروبدون_سيتوب_دروبدون": "sphinx_design.dropdown.setup_dropdown",
    "سفينكس_ديسيجن_دروبدون_فيسيت_دروبدون_تيتل": "sphinx_design.dropdown.visit_dropdown_title",
    "سفينكس_ديسيجن_دروبدون_فيسيت_دروبدون_مين": "sphinx_design.dropdown.visit_dropdown_main",
    "سفينكس_ديسيجن_ستيبس_ديبارت_ستيبس_قائمة_هتمل": "sphinx_design.steps.depart_steps_list_html",
    "سفينكس_ديسيجن_ستيبس_ديبارت_ستيبس_قائمة_ينوم": "sphinx_design.steps.depart_steps_list_enum",
    "سفينكس_ديسيجن_ستيبس_ستيب_ديريكتيف": "sphinx_design.steps.StepDirective",
    "سفينكس_ديسيجن_ستيبس_ستيب_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.steps.StepDirective.run_with_defaults",
    "سفينكس_ديسيجن_ستيبس_ستيبس_ديريكتيف": "sphinx_design.steps.StepsDirective",
    "سفينكس_ديسيجن_ستيبس_ستيبس_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.steps.StepsDirective.run_with_defaults",
    "سفينكس_ديسيجن_ستيبس_ستيبس_قائمة": "sphinx_design.steps.steps_list",
    "سفينكس_ديسيجن_ستيبس_سيتوب_ستيبس": "sphinx_design.steps.setup_steps",
    "سفينكس_ديسيجن_ستيبس_فيسيت_ستيبس_قائمة_هتمل": "sphinx_design.steps.visit_steps_list_html",
    "سفينكس_ديسيجن_ستيبس_فيسيت_ستيبس_قائمة_ينوم": "sphinx_design.steps.visit_steps_list_enum",
    "سفينكس_ديسيجن_سيتوب": "sphinx_design.setup",
    "سفينكس_ديسيجن_شاريد_إنشاء_كومبونينت": "sphinx_design.shared.create_component",
    "سفينكس_ديسيجن_شاريد_بادينج_خيار": "sphinx_design.shared.padding_option",
    "سفينكس_ديسيجن_شاريد_باسثراوغ_نص_يليمينت": "sphinx_design.shared.PassthroughTextElement",
    "سفينكس_ديسيجن_شاريد_سد_ديريكتيف": "sphinx_design.shared.SdDirective",
    "سفينكس_ديسيجن_شاريد_سد_ديريكتيف_شغّل": "sphinx_design.shared.SdDirective.run",
    "سفينكس_ديسيجن_شاريد_سد_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.shared.SdDirective.run_with_defaults",
    "سفينكس_ديسيجن_شاريد_سيتوب_كوستوم_ديريكتيفيس": "sphinx_design.shared.setup_custom_directives",
    "سفينكس_ديسيجن_شاريد_مارجين_خيار": "sphinx_design.shared.margin_option",
    "سفينكس_ديسيجن_شاريد_ماك_تشويك": "sphinx_design.shared.make_choice",
    "سفينكس_ديسيجن_شاريد_نص_اليجن": "sphinx_design.shared.text_align",
    "سفينكس_ديسيجن_شاريد_هل_كومبونينت": "sphinx_design.shared.is_component",
    "سفينكس_ديسيجن_شاريد_هل_يجنورابل_تشيلد": "sphinx_design.shared.is_ignorable_child",
    "سفينكس_ديسيجن_كاردس_سيتوب_كاردس": "sphinx_design.cards.setup_cards",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف": "sphinx_design.cards.CardDirective",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_أضف_كارد_تشيلد_كلاسيس": "sphinx_design.cards.CardDirective.add_card_child_classes",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_إنشاء_كارد": "sphinx_design.cards.CardDirective.create_card",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_بارس_كونتينت": "sphinx_design.cards.CardDirective.parse_content",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_جلب_لينك_تارجيت": "sphinx_design.cards.CardDirective.get_link_target",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.cards.CardDirective.run_with_defaults",
    "سفينكس_ديسيجن_كاردس_كارد_ديريكتيف_قسّم_كونتينت": "sphinx_design.cards.CardDirective.split_content",
    "سفينكس_ديسيجن_كاردس_كارد_فوتير_ديريكتيف": "sphinx_design.cards.CardFooterDirective",
    "سفينكس_ديسيجن_كاردس_كارد_كاراوسيل_ديريكتيف": "sphinx_design.cards.CardCarouselDirective",
    "سفينكس_ديسيجن_كاردس_كارد_كاراوسيل_ديريكتيف_شغّل_ويث_ديفاولتس": "sphinx_design.cards.CardCarouselDirective.run_with_defaults",
    "سفينكس_ديسيجن_كاردس_كارد_كونتينت": "sphinx_design.cards.CardContent",
    "سفينكس_ديسيجن_كاردس_كارد_هيدير_ديريكتيف": "sphinx_design.cards.CardHeaderDirective",
    "سفينكس_ديسيجن_كاردس_هل_كارد_كونتيكست": "sphinx_design.cards.is_card_context",
    "سفينكس_ديسيجن_يكستينسيون_أضف_أول_تيتل_كس": "sphinx_design.extension.AddFirstTitleCss",
    "سفينكس_ديسيجن_يكستينسيون_أضف_أول_تيتل_كس_ابلي": "sphinx_design.extension.AddFirstTitleCss.apply",
    "سفينكس_ديسيجن_يكستينسيون_أضف_ستاتيك_اسيتس": "sphinx_design.extension.add_static_assets",
    "سفينكس_ديسيجن_يكستينسيون_ديبارت_كونتينير": "sphinx_design.extension.depart_container",
    "سفينكس_ديسيجن_يكستينسيون_ديف": "sphinx_design.extension.Div",
    "سفينكس_ديسيجن_يكستينسيون_ديف_شغّل_ويث_ديفاولتس": "sphinx_design.extension.Div.run_with_defaults",
    "سفينكس_ديسيجن_يكستينسيون_سيتوب_يكستينسيون": "sphinx_design.extension.setup_extension",
    "سفينكس_ديسيجن_يكستينسيون_فيسيت_ديبارت_نول": "sphinx_design.extension.visit_depart_null",
    "سفينكس_ديسيجن_يكستينسيون_فيسيت_كونتينير": "sphinx_design.extension.visit_container",
    "سفينكس_ديسيجن_يكستينسيون_كابتور_ديريكتيفيس": "sphinx_design.extension.capture_directives",
    "سفينكس_ديسيجن_يكونس_أضف_فونتاويسوم_بكج": "sphinx_design.icons.add_fontawesome_pkg",
    "سفينكس_ديسيجن_يكونس_أضف_فونتاويسوم_كس": "sphinx_design.icons.add_fontawesome_css",
    "سفينكس_ديسيجن_يكونس_إنشاء_يكون_نود": "sphinx_design.icons.create_icon_node",
    "سفينكس_ديسيجن_يكونس_جلب_ماتيريال_يكون": "sphinx_design.icons.get_material_icon",
    "سفينكس_ديسيجن_يكونس_جلب_وكتيكون": "sphinx_design.icons.get_octicon",
    "سفينكس_ديسيجن_يكونس_ديبارت_فونتاويسوم_هتمل": "sphinx_design.icons.depart_fontawesome_html",
    "سفينكس_ديسيجن_يكونس_سد_يكون": "sphinx_design.icons.sd_icon",
    "سفينكس_ديسيجن_يكونس_سيتوب_يكونس": "sphinx_design.icons.setup_icons",
    "سفينكس_ديسيجن_يكونس_فونتاويسوم": "sphinx_design.icons.fontawesome",
    "سفينكس_ديسيجن_يكونس_فونتاويسوم_رول": "sphinx_design.icons.FontawesomeRole",
    "سفينكس_ديسيجن_يكونس_فونتاويسوم_رول_شغّل": "sphinx_design.icons.FontawesomeRole.run",
    "سفينكس_ديسيجن_يكونس_فيسيت_سد_يكون_سكيب": "sphinx_design.icons.visit_sd_icon_skip",
    "سفينكس_ديسيجن_يكونس_فيسيت_سد_يكون_هتمل": "sphinx_design.icons.visit_sd_icon_html",
    "سفينكس_ديسيجن_يكونس_فيسيت_فونتاويسوم_لاتيكس": "sphinx_design.icons.visit_fontawesome_latex",
    "سفينكس_ديسيجن_يكونس_فيسيت_فونتاويسوم_هتمل": "sphinx_design.icons.visit_fontawesome_html",
    "سفينكس_ديسيجن_يكونس_فيسيت_فونتاويسوم_وارنينج": "sphinx_design.icons.visit_fontawesome_warning",
    "سفينكس_ديسيجن_يكونس_قائمة_وكتيكونس": "sphinx_design.icons.list_octicons",
    "سفينكس_ديسيجن_يكونس_كل_وكتيكونس": "sphinx_design.icons.AllOcticons",
    "سفينكس_ديسيجن_يكونس_كل_وكتيكونس_شغّل_ويث_ديفاولتس": "sphinx_design.icons.AllOcticons.run_with_defaults",
    "سفينكس_ديسيجن_يكونس_ماتيريال_رول": "sphinx_design.icons.MaterialRole",
    "سفينكس_ديسيجن_يكونس_ماتيريال_رول_شغّل": "sphinx_design.icons.MaterialRole.run",
    "سفينكس_ديسيجن_يكونس_وكتيكون_رول": "sphinx_design.icons.OcticonRole",
    "سفينكس_ديسيجن_يكونس_وكتيكون_رول_شغّل": "sphinx_design.icons.OcticonRole.run",
}

SPHINX_DESIGN_CONSTS = {
    "سفينكس_ديسيجن_TYPE_تشيكينج": "sphinx_design.TYPE_CHECKING",
    "سفينكس_ديسيجن_إعداد_TYPE_تشيكينج": "sphinx_design.config.TYPE_CHECKING",
    "سفينكس_ديسيجن_إعداد_وارنينج_TYPE": "sphinx_design.config.WARNING_TYPE",
    "سفينكس_ديسيجن_اكورديون_وارنينج_TYPE": "sphinx_design.accordion.WARNING_TYPE",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ROLE_NAME_BADGE_بريفيكس": "sphinx_design.badges_buttons.ROLE_NAME_BADGE_PREFIX",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ROLE_NAME_LINK_بريفيكس": "sphinx_design.badges_buttons.ROLE_NAME_LINK_PREFIX",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ROLE_NAME_REF_بريفيكس": "sphinx_design.badges_buttons.ROLE_NAME_REF_PREFIX",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ديريكتيف_NAME_بوتون_LINK": "sphinx_design.badges_buttons.DIRECTIVE_NAME_BUTTON_LINK",
    "سفينكس_ديسيجن_بادجيس_بوتونس_ديريكتيف_NAME_بوتون_REF": "sphinx_design.badges_buttons.DIRECTIVE_NAME_BUTTON_REF",
    "سفينكس_ديسيجن_تابس_وارنينج_TYPE": "sphinx_design.tabs.WARNING_TYPE",
    "سفينكس_ديسيجن_جريدس_ديريكتيف_NAME_GRID": "sphinx_design.grids.DIRECTIVE_NAME_GRID",
    "سفينكس_ديسيجن_جريدس_ديريكتيف_NAME_GRID_ITEM": "sphinx_design.grids.DIRECTIVE_NAME_GRID_ITEM",
    "سفينكس_ديسيجن_جريدس_ديريكتيف_NAME_GRID_ITEM_CARD": "sphinx_design.grids.DIRECTIVE_NAME_GRID_ITEM_CARD",
    "سفينكس_ديسيجن_جريدس_وارنينج_TYPE": "sphinx_design.grids.WARNING_TYPE",
    "سفينكس_ديسيجن_ستيبس_ديريكتيف_NAME_STEP": "sphinx_design.steps.DIRECTIVE_NAME_STEP",
    "سفينكس_ديسيجن_ستيبس_ديريكتيف_NAME_STEPS": "sphinx_design.steps.DIRECTIVE_NAME_STEPS",
    "سفينكس_ديسيجن_ستيبس_وارنينج_TYPE": "sphinx_design.steps.WARNING_TYPE",
    "سفينكس_ديسيجن_شاريد_وارنينج_TYPE": "sphinx_design.shared.WARNING_TYPE",
    "سفينكس_ديسيجن_كاردس_CARD_كونتيكست_KEY": "sphinx_design.cards.CARD_CONTEXT_KEY",
    "سفينكس_ديسيجن_كاردس_TYPE_تشيكينج": "sphinx_design.cards.TYPE_CHECKING",
    "سفينكس_ديسيجن_كاردس_ديريكتيف_NAME_CARD": "sphinx_design.cards.DIRECTIVE_NAME_CARD",
    "سفينكس_ديسيجن_كاردس_ديريكتيف_NAME_CARD_فوتير": "sphinx_design.cards.DIRECTIVE_NAME_CARD_FOOTER",
    "سفينكس_ديسيجن_كاردس_ديريكتيف_NAME_CARD_هيدير": "sphinx_design.cards.DIRECTIVE_NAME_CARD_HEADER",
    "سفينكس_ديسيجن_كاردس_ديريكتيف_NAME_كاراوسيل": "sphinx_design.cards.DIRECTIVE_NAME_CAROUSEL",
    "سفينكس_ديسيجن_كاردس_ليجاسي_ميجراتيون_URL": "sphinx_design.cards.LEGACY_MIGRATION_URL",
    "سفينكس_ديسيجن_كاردس_وارنينج_TYPE": "sphinx_design.cards.WARNING_TYPE",
    "سفينكس_ديسيجن_يكونس_وارنينج_TYPE": "sphinx_design.icons.WARNING_TYPE",
}

IMPORT_MODULES = ['sphinx_design', 'sphinx_design.accordion', 'sphinx_design.article_info', 'sphinx_design.aside', 'sphinx_design.badges_buttons', 'sphinx_design.cards', 'sphinx_design.config', 'sphinx_design.dropdown', 'sphinx_design.extension', 'sphinx_design.grids', 'sphinx_design.icons', 'sphinx_design.shared', 'sphinx_design.steps', 'sphinx_design.tabs']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_design)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_DESIGN_HELP = [
    "# sphinx_design - مكتبة sphinx_design للغة APL",
]

_SPHINX_DESIGN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_design_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_DESIGN_CONSTS:
        return SPHINX_DESIGN_CONSTS[word]
    if word in SPHINX_DESIGN_FUNCS:
        return SPHINX_DESIGN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_DESIGN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_DESIGN_TOKEN.sub(_sphinx_design_replace, text)
