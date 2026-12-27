---
title: "Chapitre 38. Triggers sur événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Triggers sur événement</span><div class="supported-versions">Supported Versions: <a href="../18/event-triggers.html">18</a> / <strong>17</strong> / <a href="../16/event-triggers.html">16</a> / <a href="../15/event-triggers.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="trigger-example.html" title="37.4. Un exemple complet de trigger">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">37.4. Un exemple complet de trigger </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.1. Aperçu du fonctionnement des triggers sur événement</td></tr></table></div></div>

## Chapitre 38\. Triggers sur événement { id="EVENT-TRIGGERS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="event-trigger-definition.html">38.1. Aperçu du fonctionnement des triggers sur événement</a></span></dt><dt><span class="sect1"><a href="event-trigger-matrix.html">38.2. Matrice de déclenchement des triggers sur événement</a></span></dt><dt><span class="sect1"><a href="event-trigger-interface.html">38.3. Écrire des fonctions trigger sur événement en C</a></span></dt><dt><span class="sect1"><a href="event-trigger-example.html">38.4. Un exemple complet de trigger sur événement</a></span></dt><dt><span class="sect1"><a href="event-trigger-table-rewrite-example.html">38.5. Un exemple de trigger sur événement de table modifiée</a></span></dt><dt><span class="sect1"><a href="event-trigger-database-login-example.html">38.6. Exemple de trigger sur événement de connexion</a></span></dt></dl></div><a id="id-1.8.5.2" class="indexterm"></a><p>
  Afin d'améliorer le mécanisme des triggers expliqué dans <a class="xref" href="triggers.html" title="Chapitre 37. Triggers (triggers)">Chapitre 37</a>,
  <span class="productname">PostgreSQL</span> fournit également des triggers sur
  événement. À la différence des triggers normaux, qui sont attachés à une
  seule table et ne capturent que des événements DML, les triggers sur
  événements sont globaux sur une base en particulier et sont capables de
  capturer tous les événements DDL.
 </p><p>
  Comme les triggers normaux, les triggers sur événement peuvent être écrits
  dans n'importe quel langage procédural qui inclut le support des triggers
  sur événement, ou en C, mais pas en pur SQL.
 </p></div>
