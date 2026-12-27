---
title: "7.1. Aperçu"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Aperçu</span><div class="supported-versions">Supported Versions: <a href="../18/queries-overview.html">18</a> / <a href="../17/queries-overview.html">17</a> / <strong>16</strong> / <a href="../15/queries-overview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries.html" title="Chapitre 7. Requêtes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-table-expressions.html" title="7.2. Expressions de table">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 7. Requêtes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.2. Expressions de table</td></tr></table></div></div>

## 7\.1\. Aperçu { id="QUERIES-OVERVIEW" }

<div class="pgContent"><p>
   Le processus et la commande de récupération des données sont appelés une
   <em class="firstterm">requête</em>. En SQL, la commande
   <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a> est utilisée
   pour spécifier des requêtes. La
   syntaxe générale de la commande <code class="command">SELECT</code> est
   </p><pre class="synopsis">
[<span class="optional">WITH <em class="replaceable"><code>with_requêtes</code></em></span>] SELECT <em class="replaceable"><code>liste_select</code></em> FROM <em class="replaceable"><code>expression_table</code></em> [<span class="optional"><em class="replaceable"><code>specification_tri</code></em></span>]
   </pre><p>
   Les sections suivantes décrivent le détail de la liste de sélection,
   l'expression des tables et la spécification du tri. Les requêtes
   <code class="literal">WITH</code> sont traitées en dernier, car il s'agit d'une
   fonctionnalité avancée.
  </p><p>
   Un type de requête simple est de la forme :
   </p><pre class="programlisting">SELECT * FROM table1;</pre><p>
  En supposant qu'il existe une table appelée <code class="literal">table1</code>, cette
  commande récupérera toutes les lignes et toutes les colonnes, définies par
  l'utilisateur, de
  <code class="literal">table1</code>. La méthode de récupération dépend de l'application
  cliente. Par exemple, le programme <span class="application">psql</span> affichera
  une table, façon art ASCII, alors que les bibliothèques du client offriront
  des fonctions d'extraction de valeurs individuelles à partir du résultat de
  la requête. <code class="literal">*</code> comme liste de sélection signifie que toutes
  les colonnes de l'expression de table seront récupérées. Une liste de sélection
  peut aussi être un sous-ensemble des colonnes disponibles ou effectuer
  un calcul en utilisant les colonnes. Par exemple, si <code class="literal">table1</code>
  dispose des colonnes nommées <code class="literal">a</code>, <code class="literal">b</code> et <code class="literal">c</code> (et
  peut-être d'autres), vous pouvez lancer la requête suivante :
</p><pre class="programlisting">SELECT a, b + c FROM table1;</pre><p>
  (en supposant que <code class="literal">b</code> et <code class="literal">c</code> soient de type numérique).
  Voir la <a class="xref" href="queries-select-lists.html" title="7.3. Listes de sélection">Section 7.3</a> pour plus de détails.
 </p><p>
  <code class="literal">FROM table1</code> est un type très simple d'expression de
tables : il lit une seule table. En général, les expressions de tables
sont des constructions complexes de tables de base, de jointures et de
sous-requêtes. Mais vous pouvez aussi entièrement omettre l'expression de table
et utiliser la commande <code class="command">SELECT</code> comme une calculatrice :
</p><pre class="programlisting">SELECT 3 * 4;</pre><p>
  Ceci est plus utile si les expressions de la liste de sélection renvoient des
  résultats variants. Par exemple, vous pouvez appeler une fonction de cette
  façon :
</p><pre class="programlisting">SELECT random();</pre><p>
  </p></div>
