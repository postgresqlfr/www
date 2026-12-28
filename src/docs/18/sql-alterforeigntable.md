---
title: "ALTER FOREIGN TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER FOREIGN TABLE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-alterforeigntable.html">17</a> / <a href="../16/sql-alterforeigntable.html">16</a> / <a href="../15/sql-alterforeigntable.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER FOREIGN DATA WRAPPER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterforeigntable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterfunction.html" title="ALTER FUNCTION">ALTER FUNCTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERFOREIGNTABLE"></a><div class="titlepage"></div><a id="id-1.9.3.13.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER FOREIGN TABLE</span>

<div class="pgContent"><p>ALTER FOREIGN TABLE — modifie la définition de la table distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER FOREIGN TABLE [ IF EXISTS ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ]
    <em class="replaceable"><code>action</code></em> [, ... ]
ALTER FOREIGN TABLE [ IF EXISTS ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ]
    RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER FOREIGN TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER FOREIGN TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

<span class="phrase">où <em class="replaceable"><code>action</code></em> peut être :</span>

    ADD [ COLUMN ] [ IF NOT EXISTS ] <em class="replaceable"><code>nom_colonne</code></em> <em class="replaceable"><code>type_données</code></em> [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    DROP [ COLUMN ] [ IF EXISTS ] <em class="replaceable"><code>nom_colonne</code></em> [ RESTRICT | CASCADE ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> [ SET DATA ] TYPE <em class="replaceable"><code>type_données</code></em> [ COLLATE <em class="replaceable"><code>collation</code></em> ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET DEFAULT <em class="replaceable"><code>expression</code></em>
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP DEFAULT
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> { SET | DROP } NOT NULL
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET STATISTICS <em class="replaceable"><code>integer</code></em>
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET ( <em class="replaceable"><code>option_attribut</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> RESET ( <em class="replaceable"><code>option_attribut</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>column_name</code></em> SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ])
    ADD <em class="replaceable"><code>contrainte_table</code></em> [ NOT VALID ]
    VALIDATE CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em>
    DROP CONSTRAINT [ IF EXISTS ]  <em class="replaceable"><code>nom_contrainte</code></em> [ RESTRICT | CASCADE ]
    DISABLE TRIGGER [ <em class="replaceable"><code>nom_trigger</code></em> | ALL | USER ]
    ENABLE TRIGGER [ <em class="replaceable"><code>nom_trigger</code></em> | ALL | USER ]
    ENABLE REPLICA TRIGGER <em class="replaceable"><code>nom_trigger</code></em>
    ENABLE ALWAYS TRIGGER <em class="replaceable"><code>nom_trigger</code></em>
    SET WITHOUT OIDS
    INHERIT <em class="replaceable"><code>table_parent</code></em>
    NO INHERIT <em class="replaceable"><code>table_parent</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
    OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>valeur</code></em>'] [, ... ])
  </pre></div>

## Description { id="id-1.9.3.13.5" }

<div class="pgContent"><p>
   <code class="command">ALTER FOREIGN TABLE</code> modifie la définition d'une table
   distante existante. Il existe plusieurs variantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ADD [ COLUMN ] [ IF EXISTS ]</code></span></dt><dd><p>
       Ajoute une nouvelle colonne à la table distante en utilisant une syntaxe
       identique à celle de <a class="link" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><code class="command">CREATE FOREIGN
       TABLE</code></a>.
       Si <code class="literal">IF NOT EXISTS</code> est précisé et qu'une colonne existe
       déjà avec ce nom, aucune erreur n'est renvoyée.
       Contrairement au comportement de l'ajout d'une
       colonne à une table, rien ne se passe au niveau stockage : cette
       action déclare simplement qu'une nouvelle colonne est accessible via la
       table distante.
      </p></dd><dt><span class="term"><code class="literal">DROP [ COLUMN ] [ IF EXISTS ]</code></span></dt><dd><p>
       Supprime une colonne de la table. L'option <code class="literal">CASCADE</code>
       doit être utilisée lorsque des objets en dehors de la table dépendent de
       cette colonne, comme par exemple des références de clés étrangères ou des
       vues. Si <code class="literal">IF EXISTS</code> est indiqué et que la colonne
       n'existe pas, aucune erreur n'est renvoyée. Dans ce cas, un message
       d'avertissement est envoyé à la place.
      </p></dd><dt><span class="term"><code class="literal">SET DATA TYPE</code></span></dt><dd><p>
       Change le type d'une colonne de la table. Là-aussi, cela n'a aucun effet
       sur le stockage sous-jacent : cette action change simplement le type
       de la colonne, d'après <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span></dt><dd><p>
       Ces clauses ajoutent ou suppriment une valeur par défaut pour une
       colonne. Les valeurs par défaut s'appliquent seulement pour les
       prochaines commandes <code class="command">INSERT</code> et
       <code class="command">UPDATE</code> ; elles ne changent rien aux lignes déjà
       présentes dans la table.
      </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP NOT NULL</code></span></dt><dd><p>
       Autorise / refuse l'ajout de valeurs NULL dans la colonne. <code class="literal">SET
       NOT NULL</code> ne peut être utilisé que si la colonne ne contient pas
       de valeurs NULL.
      </p></dd><dt><span class="term"><code class="literal">SET STATISTICS</code></span></dt><dd><p>
       Cette clause définit pour chaque colonne l'objectif de collecte de
       statistiques pour les opérations d'<a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> ultérieures.
       Voir les clauses correspondantes de l'instruction <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a> pour plus
       de détails.
      </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>option_attribut</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )</code><br /></span><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>option_attribut</code></em> [, ... ] )</code></span></dt><dd><p>
       Cette clause définit ou met à zéro des options propres à une colonne.
       Voir les clauses correspondantes de l'instruction <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a> pour plus
       de détails.
      </p></dd><dt><span class="term">
      <code class="literal">SET STORAGE</code>
     </span></dt><dd><p>
       Cette clause configure le mode de stockage pour une colonne. Voir la
       clause similaire de <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
       TABLE</code></a> pour plus de détails. Notez que le mode de
       stockage n'a d'effet que si le wrapper de données distantes choisit de le
       prendre en compte.
      </p></dd><dt><span class="term"><code class="literal">ADD <em class="replaceable"><code>contrainte_table</code></em> [ NOT VALID ]</code></span></dt><dd><p>
       Cette clause ajoute une nouvelle contrainte à une table distante, en
       utilisant la même syntaxe que <a class="link" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><code class="command">CREATE FOREIGN
       TABLE</code></a>. Seules les contraintes <code class="literal">CHECK</code>
       et <code class="literal">NOT NULL</code> sont actuellement supportées.
      </p><p>
       Contrairement à l'ajout d'une contrainte sur une table standard, rien
       n'est tenté pour vérifier que la contrainte est vraie ; en fait,
       cette action déclare uniquement certaines conditions qui seront
       supposées vraies pour toutes les lignes de la table distante. (Voir la
       discussion dans <a class="link" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><code class="command">CREATE
       FOREIGN TABLE</code></a>.) Si la
       contrainte est marquée <code class="literal">NOT VALID</code> (autorisé seulement
       pour les contraintes <code class="literal">CHECK</code>), alors elle n'est
       pas considérée vraie mais est enregistrée pour une utilisation future.
      </p></dd><dt><span class="term"><code class="literal">VALIDATE CONSTRAINT</code></span></dt><dd><p>
       Cette clause marque la validité d'une contrainte précédemment invalide
       (<code class="literal">NOT VALID</code>). Aucune vérification n'est effectuée pour
       s'assurer de la véracité de cette indication. Les prochaines requêtes
       supposeront que les données respectent cette contrainte.
      </p></dd><dt><span class="term"><code class="literal">DROP CONSTRAINT [ IF EXISTS ]</code></span></dt><dd><p>
       Cette clause supprime la contrainte indiquée sur la table distante. Si la
       clause <code class="literal">IF EXISTS</code> est précisée et que la contrainte
       n'existe pas, aucune erreur n'est renvoyée mais un message d'information
       apparait.
      </p></dd><dt><span class="term"><code class="literal">DISABLE</code>/<code class="literal">ENABLE [ REPLICA | ALWAYS ] TRIGGER</code></span></dt><dd><p>
       Ces syntaxes configurent le déclenchement des triggers positionnés sur la
       table distante. Voir la syntaxe similaire de <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a> pour plus
       de détails.
      </p></dd><dt><span class="term"><code class="literal">SET WITHOUT OIDS</code></span></dt><dd><p>
       Procure une compatibilité de syntaxe dans le cadre de la suppression de
       la colonne système <code class="literal">oid</code>. Comme les colonnes système
       <code class="literal">oid</code> ne peuvent plus être ajoutées, cela n'a aucun
       effet.
      </p></dd><dt><span class="term"><code class="literal">INHERIT <em class="replaceable"><code>parent_table</code></em></code></span></dt><dd><p>
       Cette forme ajoute la table distante cible comme nouvel enfant de la
       table parente spécifiée. Pour plus de détails, voir la forme similaire
       dans <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
       TABLE</code></a>.
      </p></dd><dt><span class="term"><code class="literal">NO INHERIT <em class="replaceable"><code>parent_table</code></em></code></span></dt><dd><p>
       Cette forme supprime la table cible distante de la liste des enfants de
       la table parente spécifiée.
      </p></dd><dt><span class="term"><code class="literal">OWNER</code></span></dt><dd><p>
       Change le propriétaire d'une table distante. Le nouveau propriétaire est
       celui passé en paramètre.
      </p></dd><dt><span class="term"><code class="literal">OPTIONS ( [ ADD | SET | DROP ] <em class="replaceable"><code>option</code></em> ['<em class="replaceable"><code>value</code></em>'] [, ... ] )</code></span></dt><dd><p>
       Modifie les options de la table distante et de ses colonnes. L'action à
       effectuer est spécifiée par <code class="literal">ADD</code> (ajout),
       <code class="literal">SET</code> (définition) ou <code class="literal">DROP</code>
       (suppression). Si aucune action n'est mentionnée, <code class="literal">ADD</code>
       est utilisée.
      </p><p>
       Les noms des options autorisées et leurs valeurs sont spécifiques à
       chaque wrapper de données distantes. L'utilisation répétée de la même
       option n'est pas autorisée (bien qu'il soit possible qu'une option de
       table et de colonne aie le même nom). Les noms d'option et leur valeur
       sont en outre validées par la bibliothèque du wrapper de données
       distantes.
      </p></dd><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
       Change le nom d'une table distante ou le nom d'une colonne individuelle
       de la table distante. Cela n'a aucun effet sur la donnée stockée.
      </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
       Déplace la table distante dans un autre schéma.
      </p></dd></dl></div><p>
  </p><p>
   À l'exception de <code class="literal">RENAME</code> et <code class="literal">SET SCHEMA</code>,
   toutes les actions peuvent être combinées en une liste de modifications
   appliquées parallèlement. Par exemple, il est possible d'ajouter plusieurs
   colonnes et/ou de modifier plusieurs colonnes en une seule commande.
  </p><p>
   Si la commande est écrite avec <code class="literal">ALTER FOREIGN TABLE IF EXISTS
   ...</code> et que la table distante n'existe pas, aucune erreur n'est
   émise. Un message d'avertissement est émis dans ce cas.
  </p><p>
   Il faut être propriétaire de la table pour utiliser <code class="command">ALTER FOREIGN
   TABLE</code>. Pour modifier le schéma d'une table, le droit
   <code class="literal">CREATE</code> sur le nouveau schéma est requis.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la table.
   (Ces restrictions
   assurent que la modification du propriétaire ne diffère en rien de ce qu'il
   est possible de faire par la suppression et la re-création de la table.
   Néanmoins, dans tous les cas, un superutilisateur peut modifier le
   propriétaire de n'importe quelle table). Pour ajouter une colonne ou modifier
   un type de colonne, vous devez aussi détenir le droit
   <code class="literal">USAGE</code> sur le type de donnée.
  </p></div>

## Paramètres { id="id-1.9.3.13.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table à modifier.
      Si <code class="literal">ONLY</code> est spécifié avant le nom de la table, la table
      seule est modifiée. Si <code class="literal">ONLY</code> n'est pas spécifié, la
      table et toutes ses tables filles (s'il y en a) sont modifiées. En
      option, <code class="literal">*</code> peut être spécifié après le nom de la table
      pour indiquer explicitement que les tables filles sont incluses.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne, existante ou nouvelle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span></dt><dd><p>
      Le nouveau nom d'une colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la table.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_données</code></em></span></dt><dd><p>
      Le type de données de la nouvelle colonne, ou le nouveau type de données
      d'une colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>table_constraint</code></em></span></dt><dd><p>
      Nouvelle contrainte au niveau table pour la table distante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>constraint_name</code></em></span></dt><dd><p>
      Nom d'une contrainte existante à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la colonne ou de la contrainte supprimée sont
      automatiquement supprimés (par exemple, les vues référençant la colonne),
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La colonne ou la contrainte n'est pas supprimée si des objets en
      dépendent. C'est le comportement par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_trigger</code></em></span></dt><dd><p>
      Nom du trigger à activer ou désactiver.
     </p></dd><dt><span class="term"><code class="literal">ALL</code></span></dt><dd><p>
      Désactive ou active tous les triggers appartenant à la table distante.
      (Ceci requiert l'attribut superutilisateur si un des triggers est un
      trigger interne. Le moteur n'ajoute pas de tels triggers sur les tables
      distantes mais du code externe pourrait le faire.)
     </p></dd><dt><span class="term"><code class="literal">USER</code></span></dt><dd><p>
      Désactive ou active tous les triggers appartenant à la table distante,
      sauf pour les triggers internes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>parent_table</code></em></span></dt><dd><p>
      Une table parente à associer ou dissocier de cette table distante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nom d'utilisateur du nouveau propriétaire de la table distante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nom du schéma vers lequel la table distante sera déplacée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.13.7" }

<div class="pgContent"><p>
   Le mot clé <code class="literal">COLUMN</code> n'est pas nécessaire. Il peut être omis.
  </p><p>
   La cohérence avec le serveur distant n'est pas vérifiée lorsqu'une colonne
   est ajoutée ou supprimée avec la commande <code class="literal">ADD COLUMN</code> ou
   <code class="literal">DROP COLUMN</code>, lorsqu'une contrainte
   <code class="literal">CHECK</code> ou <code class="literal">NOT NULL</code> est ajoutée, ou
   encore lorsqu'un type de colonne est modifié avec l'action <code class="literal">SET DATA
   TYPE</code>. Il est ainsi de la responsabilité de l'utilisateur de
   s'assurer que la définition de la table distante est compatible avec celle du
   serveur distant.
  </p><p>
   Voir la commande <a class="link" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><code class="command">CREATE
   FOREIGN TABLE</code></a> pour une description plus complète des
   paramètres valides.
  </p></div>

## Exemples { id="id-1.9.3.13.8" }

<div class="pgContent"><p>
   Pour interdire les valeurs NULL sur une colonne :
   </p></div>

```sql
ALTER FOREIGN TABLE distributeurs ALTER COLUMN rue SET NOT NULL;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour modifier les options d'une table distante :
   </p></div>

```sql
ALTER FOREIGN TABLE mon_schema.distributeurs OPTIONS (ADD opt1 'valeur', SET opt2, 'valeur2', DROP opt3 'valeur3');
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.13.9" }

<div class="pgContent"><p>
   Les actions <code class="literal">ADD</code>, <code class="literal">DROP</code>, et <code class="literal">SET
   DATA TYPE</code> sont conformes au standard SQL. Les autres actions sont
   des extensions <span class="productname">PostgreSQL</span> du standard SQL. De
   plus, la possibilité de combiner de multiples modifications en une seule
   commande <code class="command">ALTER FOREIGN TABLE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p><p>
   La commande <code class="command">ALTER FOREIGN TABLE DROP COLUMN</code> peut être
   utilisée pour supprimer jusqu'à la dernière colonne d'une table distante,
   permettant ainsi d'obtenir une table sans colonne. Il s'agit d'une extension
   du standard SQL, qui ne permet pas de gérer des tables sans colonnes.
  </p></div>

## Voir aussi { id="id-1.9.3.13.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>, <a class="xref" href="sql-dropforeigntable.html" title="DROP FOREIGN TABLE"><span class="refentrytitle">DROP FOREIGN TABLE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER FOREIGN DATA WRAPPER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterforeigntable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterfunction.html" title="ALTER FUNCTION">ALTER FUNCTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-alterforeigntable.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_foreign_table.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
