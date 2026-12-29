# Feuilles de style et DTD de `make trad`

* `pgfr.xsl` : nos adaptations des feuilles de style de PostgreSQL
* `catalog.xml` : associe les URL de DocBook aux copies locales ci-dessous
* `docbook-xsl/` : extrait de [DocBook XSL 1.79.2](https://github.com/docbook/xslt10-stylesheets/releases/tag/release%2F1.79.2)
  (archive `docbook-xsl-nons-1.79.2.zip`), licence dans `docbook-xsl/COPYING`.
  Seuls `xhtml/`, `lib/` et `common/` (langues `en` et `fr`) sont conservés.
* `dtd/` : [DTD DocBook XML 4.5](https://archive.docbook.org/xml/4.5/docbook-xml-4.5.zip),
  licence dans `dtd/docbookx.dtd`

Ne pas modifier les fichiers de `docbook-xsl/` et `dtd/` : les adaptations vont dans `pgfr.xsl`.
