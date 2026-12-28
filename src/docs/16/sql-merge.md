---
title: "MERGE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">MERGE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-merge.html">18</a> / <a href="../17/sql-merge.html">17</a> / <strong>16</strong> / <a href="../15/sql-merge.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-lock.html" title="LOCK"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> LOCK</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-merge.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-move.html" title="MOVE">MOVE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-MERGE"></a><div class="titlepage"></div><a id="id-1.9.3.156.1" class="indexterm"></a></div>

## <span class="refentrytitle">MERGE</span>

<div class="pgContent"><p>MERGE — Insère, met à jour ou efface des lignes d'une table selon une
   condition</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
[ WITH <em class="replaceable"><code>clause_with</code></em> [, ...] ]
MERGE INTO [ ONLY ] <em class="replaceable"><code>nom_table_cible</code></em> [ * ] [ [ AS ] <em class="replaceable"><code>alias_cible</code></em> ]
    USING <em class="replaceable"><code>source_des_données</code></em> ON <em class="replaceable"><code>condition_de_jointure</code></em>
    <em class="replaceable"><code>clause_when</code></em> [...]

<span class="phrase">où <em class="replaceable"><code>source_des_données</code></em> est :</span>

    { [ ONLY ] <em class="replaceable"><code>nom_table_source</code></em> [ * ] | ( <em class="replaceable"><code>requête_source</code></em> ) } [ [ AS ] <em class="replaceable"><code>alias_source</code></em> ]

<span class="phrase">et <em class="replaceable"><code>clause_when</code></em> est :</span>

    { WHEN MATCHED [ AND <em class="replaceable"><code>condition</code></em> ] THEN { <em class="replaceable"><code>merge_update</code></em> | <em class="replaceable"><code>merge_delete</code></em> | DO NOTHING } |
      WHEN NOT MATCHED [ AND <em class="replaceable"><code>condition</code></em> ] THEN { <em class="replaceable"><code>merge_insert</code></em> | DO NOTHING } }

<span class="phrase">et <em class="replaceable"><code>merge_insert</code></em> est :</span>

    INSERT [( <em class="replaceable"><code>nom_colonne</code></em> [, ...] )]
        [ OVERRIDING { SYSTEM | USER } VALUE ]
        { VALUES ( { <em class="replaceable"><code>expression</code></em> | DEFAULT } [, ...] ) | DEFAULT VALUES }

<span class="phrase">et <em class="replaceable"><code>merge_update</code></em> est :</span>

    UPDATE SET { <em class="replaceable"><code>nom_de_colonne</code></em> = { <em class="replaceable"><code>expression</code></em> | DEFAULT } |
                 ( <em class="replaceable"><code>nom_de_colonne</code></em> [, ...] ) = [ ROW ] ( { <em class="replaceable"><code>expression</code></em> | DEFAULT } [, ...] ) |
                 ( <em class="replaceable"><code>nom_de_colonne</code></em> [, ...] ) = ( <em class="replaceable"><code>sous-SELECT</code></em> )
               } [, ...]

<span class="phrase">et <em class="replaceable"><code>merge_delete</code></em> est :</span>

    DELETE
</pre></div>

## Description { id="id-1.9.3.156.5" }

<div class="pgContent"><p>
   <code class="command">MERGE</code> exécute des actions qui modifient des lignes dans
   la table cible identifiée par
   <em class="replaceable"><code>nom_table_cible</code></em>, à partir d'une
   <em class="replaceable"><code>source_des_données</code></em>.
   <code class="command">MERGE</code> est un ordre <acronym class="acronym">SQL</acronym> qui, à lui seul
   et selon la condition, peut opérer un <code class="command">INSERT</code>, un
   <code class="command">UPDATE</code> ou un <code class="command">DELETE</code> sur des lignes, une
   tâche qui nécessiterait sinon de multiples appels en langage procédural.
  </p><p>
   Tout d'abord, la commande <code class="command">MERGE</code> fait une jointure entre
   <em class="replaceable"><code>source_des_données</code></em> et
   la table cible, ce qui donne
   zéro ou plus ligne(s) candidates au changement. Pour chacune, on définit le
   statut <code class="literal">MATCHED</code> ou <code class="literal">NOT MATCHED</code> une fois
   pour toutes ; puis les clauses <code class="literal">WHEN</code> sont évaluées
   dans l'ordre spécifié. Pour chaque ligne candidate à un changement, la
   première clause évaluée à true est exécutée. Au plus une clause
   <code class="literal">WHEN</code> est exécutée pour chaque ligne candidate au
   changement.
  </p><p>
   Les opérations de <code class="command">MERGE</code> ont le même effet que les
   commandes <code class="command">UPDATE</code>, <code class="command">INSERT</code>, ou
   <code class="command">DELETE</code> de même nom. La syntaxe de ces commandes diffère,
   notamment sur l'absence de clause <code class="literal">WHERE</code> et de nom de
   table.  Toutes les actions opèrent sur la table cible,
   bien que des modifications
   sur d'autres tables puissent être faites en passant par des triggers.
  </p><p>
   Si <code class="literal">DO NOTHING</code> est précisé, la ligne source est passée.
   Comme les actions sont évaluées dans l'ordre spécifié, il peut être pratique
   de sauter les lignes source sans intérêt avant une gestion plus fine.
  </p><p>
   Il n'y a pas de droit <code class="literal">MERGE</code> dédié.  Si vous spécifiez une
   mise à jour, vous devez posséder le droit <code class="literal">UPDATE</code> sur les
   colonnes de la table cible mentionnées dans la clause <code class="literal">SET</code>.
   Pour une insertion, vous devez posséder le droit <code class="literal">INSERT</code>
   sur la table cible.  Et pour une suppression, vous devez posséder le droit
   <code class="literal">DELETE</code> sur la table cible.  Si vous ajoutez une action
   <code class="literal">DO NOTHING</code>, vous devrez avoir le droit
   <code class="literal">SELECT</code> sur au moins une colonne de la table cible.  Vous
   aurez aussi besoin du droit <code class="literal">SELECT</code> sur toute colonne de
   <em class="replaceable"><code>source_des_données</code></em> et sur toute
   colonne de la table cible référencée dans toute <code class="literal">condition</code>
   (incluant <code class="literal">condition_jointure</code>) ou
   <code class="literal">expression</code>.  Les droits sont testés et vérifiés une fois
   au démarrage de l'ordre, que les clauses <code class="literal">WHEN</code> concernées
   soient exécutées ou pas.
  </p><p>
   <code class="command">MERGE</code> n'est pas supporté si la table cible
   est une vue matérialisée, une
   table étrangère, ou si des règles y ont été posées.
  </p></div>

## Paramètres { id="id-1.9.3.156.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>requête_with</code></em></span></dt><dd><p>
      La clause <code class="literal">WITH</code> vous permet d'ajouter une ou plusieurs
      sous-requêtes pouvant être référencées dans la requête
      <code class="command">MERGE</code>. Voir <a class="xref" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Section 7.8</a> et
      <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> pour des détails. Notez que
      <code class="literal">WITH RECURSIVE</code> n'est pas supporté par
      <code class="command">MERGE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table_cible</code></em></span></dt><dd><p>
      Nom (éventuellement qualifié du schéma) de la table cible où fusionner des
      informations.
      Si <code class="literal">ONLY</code> est indiqué avant le nom de la table, les
      lignes correspondantes sont mises à jour ou supprimées uniquement dans la
      table nommée. Si <code class="literal">ONLY</code> n'est pas indiquée, les lignes
      correspondantes sont aussi mises à jour ou supprimées des tables héritant
      de la table nommée. <code class="literal">*</code> peut être indiquée en option
      après le nom de la table pour indiquer explicitement que les tables
      enfants sont inclus. Le mot clé <code class="literal">ONLY</code> et l'option
      <code class="literal">*</code> n'affectent pas les actions d'insertion, qui insèrent
      toujours uniquement dans la table nommée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias_cible</code></em></span></dt><dd><p>
      Un nom à substituer à la table cible. Quand un alias est fourni, il cache
      complètement le nom réel de la table.  Par exemple, avec <code class="literal">MERGE
      INTO foo AS f</code>, le reste de l'ordre <code class="command">MERGE</code>
      devra appeler la table avec <code class="literal">f</code> et non
      <code class="literal">foo</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table_source</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du schéma) de la table, vue ou table de
      transition source.
      Si <code class="literal">ONLY</code> est précisé avant le nom de la table, les
      lignes correspondantes sont inclus uniquement à partir de la table nommée.
      Si <code class="literal">ONLY</code> n'est pas indiqué, les lignes correspondantes
      sont aussi incluses à partir des tables héritant de la table nommée. En
      option, <code class="literal">*</code> peut être ajouté après le nom de la table
      pour indiquer explicitement que les tables enfants sont incluses.
     </p></dd><dt><span class="term"><em class="replaceable"><code>requête_source</code></em></span></dt><dd><p>
      Une requête (commande <code class="command">SELECT</code> ou
      <code class="command">VALUES</code>) fournissant les lignes à fusionner dans
      la table cible. Se référer
      à la documentation de <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> ou <a class="xref" href="sql-values.html" title="VALUES"><span class="refentrytitle">VALUES</span></a> pour une description des syntaxes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>alias_source</code></em></span></dt><dd><p>
      Un nom substitut de la source de données. Quand un alias est fourni, il
      cache complètement le nom réel de la table ou le fait qu'une requête ait
      été fournie.
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition_de_jointure</code></em></span></dt><dd><p>
      <em class="replaceable"><code>condition_de_jointure</code></em> est une
      expression dont le résultat est un <code class="type">boolean</code> (similaire à une
      clause <code class="literal">WHERE</code>), lequel indique quelles lignes de
      <em class="replaceable"><code>source_des_données</code></em>
      correspondent à des lignes dans la table cible.
     </p><div class="warning"><h3 class="title">Avertissement</h3><p>
       Seules les colonnes de la table cible que l'on tente de
       rapprocher de <em class="replaceable"><code>source_des_données</code></em> devraient apparaître
       dans <em class="replaceable"><code>condition_de_jointure</code></em>.
       Les sous-expressions de la condition qui ne référencent que la table
       cible peuvent affecter le choix
       de l'action, souvent de manière surprenante.
      </p></div></dd><dt><span class="term"><em class="replaceable"><code>clause_when</code></em></span></dt><dd><p>
      Au moins une clause <code class="literal">WHEN</code> est nécessaire.
     </p><p>
      Si la clause <code class="literal">WHEN</code> indique <code class="literal">WHEN
      MATCHED</code> et que la ligne candidate correspond à une ligne de
      la table cible, et si
      <em class="replaceable"><code>condition</code></em> est absente ou
      évaluée à <code class="literal">true</code>, alors la clause <code class="literal">WHEN</code>
      est exécutée.
     </p><p>
      À l'inverse, si la clause <code class="literal">WHEN</code> indique <code class="literal">WHEN
      NOT MATCHED</code>, et que la ligne candidate n'a pas de ligne
      correspondante dans la table cible, et si <em class="replaceable"><code>condition</code></em> est absente ou évaluée à
      <code class="literal">true</code>, alors la clause <code class="literal">WHEN</code> est
      exécutée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
      Une expression dont le résultat est un <code class="type">boolean</code>. Si cette
      expression renvoie <code class="literal">true</code>, alors la clause
      <code class="literal">WHEN</code> qu'elle accompagne est exécutée pour la ligne en
      cours.
     </p><p>
      Une condition d'une clause <code class="literal">WHEN MATCHED</code> peut se référer
      à des colonnes de la relation source comme de la cible. Une condition
      d'une clause <code class="literal">WHEN NOT MATCHED</code> ne peut se référer qu'à
      des colonnes de la relation source, puisque, par définition, il n'y a pas
      de ligne correspondante dans la cible. Seuls les attributs système de la
      table cible sont accessibles.
     </p></dd><dt><span class="term"><em class="replaceable"><code>merge_insert</code></em></span></dt><dd><p>
      Spécification de la clause <code class="literal">INSERT</code> qui insère une ou
      plusieurs lignes dans la table cible. Les noms des colonnes cibles peuvent
      être listés dans n'importe quel ordre. Si aucune liste n'est donnée, le
      défaut est l'ensemble des colonnes de la table dans leur ordre de
      déclaration.
     </p><p>
      Chaque colonne absente de la liste des champs, explicite ou implicite,
      sera remplie par une valeur par défaut, soit sa valeur par défaut
      déclarée, soit NULL.
     </p><p>
      Si la table cible est une
      table partitionnée, chaque ligne est routée vers la partition appropriée
      et insérée dedans. Si la table cible est une partition, une
      erreur se produira si une ligne quelconque viole la contrainte de
      partitionnement.
     </p><p>
      Les noms de colonnes ne peuvent être spécifiés qu'une fois. Les commandes
      <code class="command">INSERT</code> ne peuvent pas contenir des sous-SELECT.
     </p><p>
      Une seule clause <code class="literal">VALUES</code> peut être spécifiée. Elle ne
      peut se référer qu'à des colonnes de la table source, puisque par
      définition il n'y a pas de ligne cible correspondante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>merge_update</code></em></span></dt><dd><p>
      Spécification de la commande <code class="literal">UPDATE</code> qui met à jour la
      ligne courante de la table cible. Les noms de colonnes ne
      peuvent être utilisés plus d'une fois.
     </p><p>
      Ne sont permis ni un nom de table, ni une clause <code class="literal">WHERE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>merge_delete</code></em></span></dt><dd><p>
      Spécifie une action <code class="literal">DELETE</code> qui efface la ligne courante
      de la table cible.
      N'incluez ni le nom de la table ni aucune autre clause, comme vous le
      feriez pour une commande <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_de_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne dans la table cible. Au besoin, il peut être
      complété avec un nom de sous-champ ou un indice de tableau. (N'insérer
      que dans certains champs d'une colonne composée laisse les autres champs à
      NULL). N'incluez pas le nom de la table dans la définition d'une colonne
      cible.
     </p></dd><dt><span class="term"><code class="literal">OVERRIDING SYSTEM VALUE</code></span></dt><dd><p>
      Sans cette clause, une erreur sera levée si une valeur explicite (autre
      que <code class="literal">DEFAULT</code>) est spécifiée pour une colonne identité
      définie comme <code class="literal">GENERATED ALWAYS</code>. Cette clause passe
      outre à la restriction.
     </p></dd><dt><span class="term"><code class="literal">OVERRIDING USER VALUE</code></span></dt><dd><p>
      Avec cette clause, toutes les valeurs fournies pour des colonnes identité
      définies comme <code class="literal">GENERATED BY DEFAULT</code> sont ignorées, et
      les valeurs générées par séquence sont appliquées.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT VALUES</code></span></dt><dd><p>
      Toutes les colonnes seront remplies avec leur valeur par défaut. (Une
      clause <code class="literal">OVERRIDING</code> n'est alors pas permise.)
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une expression à assigner à une colonne. Au sein d'une clause
      <code class="literal">WHEN MATCHED</code>, elle peut utiliser des valeurs de la
      ligne originale dans la table cible, et des valeurs de la ligne issue de
      <em class="replaceable"><code>source_des_données</code></em>. Dans une clause <code class="literal">WHEN NOT
      MATCHED</code>, l'expression peut utiliser des valeurs de
      <em class="replaceable"><code>source_des_données</code></em>.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
      Positionne une colonne à sa valeur par défaut (qui sera
      <code class="literal">NULL</code> si aucune n'a été définie).
     </p></dd><dt><span class="term"><em class="replaceable"><code>sous-SELECT</code></em></span></dt><dd><p>
      Une sous-requête <code class="literal">SELECT</code> qui produit autant de colonnes
      en sortie que celles listées dans la liste de colonnes entre parenthèses
      la précédent. La sous-requête ne doit pas renvoyer plus d'une ligne quand
      elle est exécutée. Si elle renvoie une ligne, la valeur de ses colonnes
      est affectée aux colonnes cibles ; si elle ne renvoie aucune ligne,
      des valeurs NULL sont affectées aux colonnes cibles. La sous-requête
      peut faire référence aux valeurs de la ligne originale dans la table
      cible, et aux valeurs provenant de la ligne
      <em class="replaceable"><code>source_de_donnees</code></em>.
     </p></dd></dl></div></div>

## Résultats { id="id-1.9.3.156.7" }

<div class="pgContent"><p>
   Si elle termine avec succès, la commande <code class="command">MERGE</code> renvoie un
   résultat de la forme :
</p><pre class="screen">
MERGE <em class="replaceable"><code>nombre_total</code></em>
</pre><p>
   <em class="replaceable"><code>nombre_total</code></em> est le nombre total
   des lignes changées (qu'elles aient été insérées, mises à jour ou effacées).
   Si <em class="replaceable"><code>nombre_total</code></em> vaut 0, aucune
   ligne n'a été changée de quelque manière que ce soit.
  </p></div>

## Notes { id="id-1.9.3.156.8" }

<div class="pgContent"><p>
   Les étapes suivantes se déroulent pendant l'exécution
   de <code class="command">MERGE</code>.
   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Exécute tous les triggers <code class="literal">BEFORE STATEMENT</code> de chaque
      action spécifiée, que leur clause <code class="literal">WHEN</code> renvoie quelque
      chose ou non.
     </p></li><li class="listitem"><p>
      Fait une jointure entre la source et la table cible. La requête
      résultante sera optimisée comme à l'habitude, et produira un ensemble de
      lignes candidates au changement.  Pour chacune :

      </p><div class="orderedlist"><ol class="orderedlist" type="a"><li class="listitem"><p>
         Évalue pour chaque ligne si elle a une correspondance
         (<code class="literal">MATCHED</code>) ou pas (<code class="literal">NOT MATCHED</code>).
        </p></li><li class="listitem"><p>
         Teste chaque condition <code class="literal">WHEN</code> dans l'ordre spécifié
         jusqu'à ce qu'une renvoie true.
        </p></li><li class="listitem"><p>
         Quand une condition renvoie true, exécute les actions suivantes :

         </p><div class="orderedlist"><ol class="orderedlist" type="i"><li class="listitem"><p>
            exécute tous les triggers <code class="literal">BEFORE ROW</code> qui se
            déclenchent sur ce type d'action ;
           </p></li><li class="listitem"><p>
            exécute l'action spécifiée, en vérifiant toutes les contraintes sur
            la table cible ;
           </p></li><li class="listitem"><p>
            exécute tous les triggers <code class="literal">AFTER ROW</code> qui se
            déclenchent sur ce type d'action.
           </p></li></ol></div><p>
        </p></li></ol></div><p>
     </p></li><li class="listitem"><p>
      Exécute tous les triggers <code class="literal">AFTER STATEMENT</code> pour les
      actions spécifiées, qu'elles se soient ou non réellement produites. C'est
      équivalent à un ordre <code class="command">UPDATE</code> qui ne modifie aucune
      ligne.
     </p></li></ol></div><p>

   En résumé, les triggers de niveau instruction (par exemple
   <code class="command">INSERT</code>) seront déclenchés à chaque
   <span class="emphasis"><em>spécification</em></span> d'une action de leur genre. Par contre,
   les triggers de niveau ligne se déclencheront uniquement pour les types
   d'événements <span class="emphasis"><em>exécutés</em></span>. Ainsi un ordre
   <code class="command">MERGE</code> peut déclencher à la fois des triggers sur
   instruction <code class="command">UPDATE</code> et sur <code class="command">INSERT</code>, même
   si seuls des triggers de ligne sur <code class="command">UPDATE</code> sont déclenchés.
  </p><p>
   Vous devez vous assurer que la jointure produit au plus une ligne candidate
   pour chaque ligne de la source. En d'autres termes, une ligne cible ne
   devrait pas être jointe à plus d'une ligne de données source. Si cela devait
   arriver, une seule ligne parmi les candidates sera utilisée pour modifier la
   ligne cible ; une erreur sera levée lors des tentatives suivantes de
   modification de la ligne.  Cela peut arriver si des triggers sur ligne
   modifient la table cible et que les lignes modifiées sont par la suite aussi
   modifiées par <code class="command">MERGE</code>. Si l'action répétée est un
   <code class="command">INSERT</code>, cela provoquera une violation d'unicité, alors que
   des ordres <code class="command">UPDATE</code> ou <code class="command">DELETE</code> répétés
   causeront une violation de cardinalité ; ce dernier comportement est
   exigé par le standard <acronym class="acronym">SQL</acronym>. Cela diffère du comportement
   historique de <span class="productname">PostgreSQL</span> dans les jointures au
   sein d'ordres <code class="command">UPDATE</code> et <code class="command">DELETE</code>, où le
   deuxième essai de modification d'une même ligne est simplement ignoré, tout
   comme les suivants.
  </p><p>
   Si une clause <code class="literal">WHEN</code> omet une sous-clause
   <code class="literal">AND</code>, elle devient la clause finale atteinte pour ce type
   (<code class="literal">MATCHED</code> ou <code class="literal">NOT MATCHED</code>). Si une autre
   clause <code class="literal">WHEN</code> est spécifiée pour le même type, elle serait
   probablement inatteignable et une erreur est levée. Si aucune clause finale
   n'est spécifiée pour un type, il est possible qu'aucune action ne soit
   exécutée pour la ligne candidate.
  </p><p>
   L'ordre dans lequel les lignes seront générées depuis la source des données
   est par défaut indéterminé. Au besoin, une <em class="replaceable"><code>requête_source</code></em> peut être utilisée pour
   définir un ordre cohérent, qui pourrait être nécessaire pour éviter des
   verrous mutuels entre transactions simultanées.
  </p><p>
   Il n'y a pas de clause <code class="literal">RETURNING</code> à une commande
   <code class="command">MERGE</code>. Les action <code class="command">INSERT</code>,
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> ne peuvent contenir de
   clauses <code class="literal">RETURNING</code> ou <code class="literal">WITH</code>.
  </p><p>
   Quand <code class="command">MERGE</code> est lancé en parallèle à d'autres commandes
   qui modifient la table cible, les règles usuelles d'isolation des
   transactions s'appliquent ; voir <a class="xref" href="transaction-iso.html" title="13.2. Isolation des transactions">Section 13.2</a> pour
   une explication du comportement de chaque niveau d'isolation.  Comme
   alternative permettant de lancer un ordre <code class="command">UPDATE</code> en même
   temps que se déroule un <code class="command">INSERT</code>, vous pouvez considérer
   <code class="command">INSERT ... ON CONFLICT</code>.  Il y a beaucoup de différences
   entre les deux ordres, et leurs limites diffèrent, si bien qu'ils ne sont pas
   interchangeables.
  </p></div>

## Exemples { id="id-1.9.3.156.9" }

<div class="pgContent"><p>
   Effectue une maintenance sur <code class="literal">customer_accounts</code> à partir de
   nouvelles <code class="literal">recent_transactions</code>.

</p></div>

```sql
MERGE INTO customer_account ca
USING recent_transactions t
ON t.customer_id = ca.customer_id
WHEN MATCHED THEN
  UPDATE SET balance = balance + transaction_value
WHEN NOT MATCHED THEN
  INSERT (customer_id, balance)
  VALUES (t.customer_id, t.transaction_value);
```

<div class="pgContent"><p>
  </p><p>
   Notez que c'est exactement la même chose que l'ordre suivant, car le résultat
   du <code class="literal">MATCHED</code> ne change pas pendant l'exécution.

</p></div>

```sql
MERGE INTO customer_account ca
USING (SELECT customer_id, transaction_value FROM recent_transactions) AS t
ON t.customer_id = ca.customer_id
WHEN MATCHED THEN
  UPDATE SET balance = balance + transaction_value
WHEN NOT MATCHED THEN
  INSERT (customer_id, balance)
  VALUES (t.customer_id, t.transaction_value);
```

<div class="pgContent"><p>
  </p><p>
   Tente d'insérer un nouvel article dans un stock avec sa quantité. Si
   l'article existe déjà, met plutôt à jour son stock existant. Interdit les
   entrées avec un stock à zéro.

</p></div>

```sql
MERGE INTO wines w
USING wine_stock_changes s
ON s.winename = w.winename
WHEN NOT MATCHED AND s.stock_delta > 0 THEN
  INSERT VALUES(s.winename, s.stock_delta)
WHEN MATCHED AND w.stock + s.stock_delta > 0 THEN
  UPDATE SET stock = w.stock + s.stock_delta
WHEN MATCHED THEN
  DELETE;
```

<div class="pgContent"><p>

   La table <code class="literal">wine_stock_changes</code> peut être, par exemple, une
   table temporaire récemment chargée dans la base.
  </p></div>

## Compatibilité { id="id-1.9.3.156.10" }

<div class="pgContent"><p>
    Cette commande se conforme au standard <acronym class="acronym">SQL</acronym>.
  </p><p>
   La clause <code class="literal">WITH</code> et l'action <code class="literal">DO NOTHING</code>
   sont des extensions au standard <acronym class="acronym">SQL</acronym>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-lock.html" title="LOCK"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> LOCK</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-merge.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-move.html" title="MOVE">MOVE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-merge.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/merge.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
