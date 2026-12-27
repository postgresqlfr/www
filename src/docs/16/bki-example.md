---
title: "75.6. Exemple BKI"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="bki.html">Déclaration du catalogue système et contenu initial</a></span> » <span class="breadcrumb-node">Exemple BKI</span><div class="supported-versions">Supported Versions: <a href="../18/bki-example.html">18</a> / <a href="../17/bki-example.html">17</a> / <strong>16</strong> / <a href="../15/bki-example.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bki-structure.html" title="75.5. Structure du fichier BKI de « bootstrap »">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="bki.html" title="Chapitre 75. Déclaration du catalogue système et contenu initial">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="planner-stats-details.html" title="Chapitre 76. Comment le planificateur utilise les statistiques">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">75.5. Structure du fichier <acronym class="acronym">BKI</acronym> de <span class="quote">« <span class="quote">bootstrap</span> »</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 76. Comment le planificateur utilise les statistiques</td></tr></table></div></div>

## 75\.6\. Exemple BKI { id="BKI-EXAMPLE" }

<div class="pgContent"><p>
   La séquence de commandes suivante crée la table
   <code class="literal">test_table</code> avec l'OID 420, trois colonnes
   <code class="literal">oid</code>, <code class="literal">cola</code> et <code class="literal">colb</code> de types respectifs
   <code class="type">oid</code>, <code class="type">int4</code> et <code class="type">text</code> et insère deux lignes dans la
   table :
   </p><pre class="programlisting">create test_table 420 (oid = oid, cola = int4, colb = text)
open test_table
insert ( 421 1 'valeur 1' )
insert ( 422 2 _null_ )
close test_table
   </pre><p>
  </p></div>
