---
title: "3.2. Vues"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Vues</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-views.html">18</a> / <a href="../17/tutorial-views.html">17</a> / <a href="../16/tutorial-views.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-advanced-intro.html" title="3.1. Introduction">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-fk.html" title="3.3. Clés étrangères">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">3.1. Introduction </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 3.3. Clés étrangères</td></tr></table></div></div>

## 3\.2\. Vues { id="TUTORIAL-VIEWS" }

<div class="pgContent"><a id="id-1.4.5.3.2" class="indexterm"></a><p>
   Se référer aux requêtes de la <a class="xref" href="tutorial-join.html" title="2.6. Jointures entre les tables">Section 2.6</a>. Si la liste
   des enregistrements du temps et des villes est d'un intérêt particulier
   pour l'application considérée, mais qu'il devient contraignant de saisir la
   requête à chaque utilisation, il est possible de créer une
   <em class="firstterm">vue</em> avec la requête. De ce fait, la requête est
   nommée et il peut y être fait référence de la même façon qu'il est fait
   référence à une table :

   </p><pre class="programlisting">CREATE VIEW ma_vue AS
    SELECT nom, t_basse, t_haute, prcp, date, emplacement
        FROM temps, villes
        WHERE ville = nom;

SELECT * FROM ma_vue;</pre><p>
   </p><p>
    L'utilisation des vues est un aspect clé d'une bonne conception des bases
    de données SQL. Les vues permettent d'encapsuler les détails de la
    structure des tables. Celle-ci peut alors changer avec l'évolution de
    l'application, tandis que l'interface reste constante.
   </p><p>
    Les vues peuvent être utilisées dans quasiment toutes les situations où une
    vraie table est utilisable. De plus, il n'est pas inhabituel de construire
    des vues reposant sur d'autres vues.
   </p></div>
