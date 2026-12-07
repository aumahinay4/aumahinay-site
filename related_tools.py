"""'Related tax tools' bar (Butch 2026-12-07): the four tax calculators, in the Free Tools menu order, shown below the
disclaimer on each calculator page, with the current page marked. Addresses are written out here so this module
imports nothing from the calculator modules."""

import tags as t

TAX_TOOLS = [("/tools/rpt-calculator/", "Real Property Tax"), ("/tools/transfer-tax-calculator/", "Transfer Tax"),
             ("/tools/business-tax-calculator/", "Business Tax"), ("/tools/cedula-calculator/", "Community Tax (Cedula)")]


def tax_tools_bar(current):
    return t.div(t.p("Related tax tools", class_="eyebrow"),
                 t.div([t.span(label, class_="here", aria_current="page") if href == current else
                        t.a(label, href=href) for href, label in TAX_TOOLS], class_="lbt-tools"),
                 class_="lbt-related", role="navigation", aria_label="Related tax tools")
