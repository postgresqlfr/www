---
title: "Chapitre 41. Système de règles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Système de règles</span><div class="supported-versions">Supported Versions: <a href="../18/rules.html">18</a> / <a href="../17/rules.html">17</a> / <strong>16</strong> / <a href="../15/rules.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-trigger-table-rewrite-example.html" title="40.5. Un exemple de trigger sur événement de table modifiée">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="querytree.html" title="41.1. Arbre de requêtes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">40.5. Un exemple de trigger sur événement de table modifiée </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 41.1. Arbre de requêtes</td></tr></table></div></div>

## Chapitre 41\. Système de règles { id="RULES" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="querytree.html">41.1. Arbre de requêtes</a></span></dt><dt><span class="sect1"><a href="rules-views.html">41.2. Vues et système de règles</a></span></dt><dd><dl><dt><span class="sect2"><a href="rules-views.html#RULES-SELECT">41.2.1. Fonctionnement des règles <code class="command">select</code></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-NON-SELECT">41.2.2. Règles de vue dans des instructions autres que <code class="command">select</code></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-POWER">41.2.3. Puissance des vues dans <span class="productname">PostgreSQL</span></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-UPDATE">41.2.4. Mise à jour d'une vue</a></span></dt></dl></dd><dt><span class="sect1"><a href="rules-materializedviews.html">41.3. Vues matérialisées</a></span></dt><dt><span class="sect1"><a href="rules-update.html">41.4. Règles sur <code class="command">insert</code>, <code class="command">update</code> et
   <code class="command">delete</code></a></span></dt><dd><dl><dt><span class="sect2"><a href="rules-update.html#RULES-UPDATE-HOW">41.4.1. Fonctionnement des règles de mise à jour</a></span></dt><dt><span class="sect2"><a href="rules-update.html#RULES-UPDATE-VIEWS">41.4.2. Coopération avec les vues</a></span></dt></dl></dd><dt><span class="sect1"><a href="rules-privileges.html">41.5. Règles et droits</a></span></dt><dt><span class="sect1"><a href="rules-status.html">41.6. Règles et statut de commande</a></span></dt><dt><span class="sect1"><a href="rules-triggers.html">41.7. Règles contre triggers</a></span></dt></dl></div><a id="id-1.8.6.2" class="indexterm"></a><p>
  Ce chapitre discute du système de règles dans
  <span class="productname">PostgreSQL</span>. Les systèmes de règles de
  production sont simples conceptuellement mais il existe de nombreux points
  subtils impliqués dans leur utilisation.
 </p><p>
  Certains autres systèmes de bases de données définissent des règles actives
  pour la base de données, conservées habituellement en tant que procédures
  stockées et triggers. Avec <span class="productname">PostgreSQL</span>, elles
  peuvent aussi être implémentées en utilisant des fonctions et des
  triggers.
 </p><p>
  Le système de règles (plus précisément, le système de règles de
  réécriture de requêtes) est totalement différent des procédures stockées et
  des triggers. Il modifie les requêtes pour prendre en considération les
  règles puis passe la requête modifiée au planificateur de requêtes pour
  planification et exécution. Il est très puissant et peut être utilisé pour
  beaucoup de choses comme des procédures en langage de requêtes, des vues et
  des versions. Les fondations théoriques et la puissance de ce système de
  règles sont aussi discutées dans <a class="xref" href="biblio.html#STON90B">[ston90b]</a> et <a class="xref" href="biblio.html#ONG90">[ong90]</a>.
 </p></div>
