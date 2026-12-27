---
title: "9.23. Fonctions de support pour la commande Merge"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions de support pour la commande Merge</span><div class="supported-versions">Supported Versions: <a href="../18/functions-merge-support.html">18</a> / <strong>17</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-window.html" title="9.22. Fonctions de fenêtrage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-subquery.html" title="9.24. Expressions de sous-requêtes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.22. Fonctions de fenêtrage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.24. Expressions de sous-requêtes</td></tr></table></div></div>

## 9\.23\. Fonctions de support pour la commande Merge { id="FUNCTIONS-MERGE-SUPPORT" }

<div class="pgContent"><a id="id-1.5.8.29.2" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> inclut une fonction de support pour
   la commande merge qui peut être utilisée dans une liste
   <code class="literal">RETURNING</code> d'une commande <a class="xref" href="sql-merge.html" title="MERGE"><span class="refentrytitle">MERGE</span></a>
   pour identifier l'action à prendre pour chaque ligne : voir <a class="xref" href="functions-merge-support.html#FUNCTIONS-MERGE-SUPPORT-TABLE" title="Tableau 9.66. Fonctions de support de merge">Tableau 9.66</a>.
  </p><div class="table" id="FUNCTIONS-MERGE-SUPPORT-TABLE"><p class="title"><strong>Tableau 9.66. Fonctions de support de merge</strong></p><div class="table-contents"><table class="table" summary="Fonctions de support de merge" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
       Fonction
      </p>
      <p>
       Description
      </p></th></tr></thead><tbody><tr><td id="MERGE-ACTION" class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.29.4.2.2.1.1.1.1" class="indexterm"></a>
       <code class="function">merge_action</code> ( )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie la commande d'action du merge à exécuter pour la ligne
       courante. Les valeurs possibles sont <code class="literal">'INSERT'</code>,
       <code class="literal">'UPDATE'</code> ou <code class="literal">'DELETE'</code>.
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Exemple :
</p><pre class="screen">
MERGE INTO products p
  USING stock s ON p.product_id = s.product_id
  WHEN MATCHED AND s.quantity &gt; 0 THEN
    UPDATE SET in_stock = true, quantity = s.quantity
  WHEN MATCHED THEN
    UPDATE SET in_stock = false, quantity = 0
  WHEN NOT MATCHED THEN
    INSERT (product_id, in_stock, quantity)
      VALUES (s.product_id, true, s.quantity)
  RETURNING merge_action(), p.*;

 merge_action | product_id | in_stock | quantity
--------------+------------+----------+----------
 UPDATE       |       1001 | t        |       50
 UPDATE       |       1002 | f        |        0
 INSERT       |       1003 | t        |       10
</pre><p>
  </p><p>
   Notez que cette fonction peut seulement être utilisée dans la liste
   <code class="literal">RETURNING</code> d'une commande <code class="command">MERGE</code>.
   L'utiliser dans toute autre partie d'une requête renverra une erreur.
  </p></div>
