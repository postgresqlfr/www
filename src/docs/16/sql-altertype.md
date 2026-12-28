---
title: "ALTER TYPE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TYPE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altertype.html">18</a> / <a href="../17/sql-altertype.html">17</a> / <strong>16</strong> / <a href="../15/sql-altertype.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altertrigger.html" title="ALTER TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altertype.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteruser.html" title="ALTER USER">ALTER USER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERTYPE"></a><div class="titlepage"></div><a id="id-1.9.3.42.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TYPE</span>

<div class="pgContent"><p>
   ALTER TYPE
   — 
   Modifier la définition d'un type
  </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER TYPE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TYPE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TYPE <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER TYPE <em class="replaceable"><code>name</code></em> RENAME ATTRIBUTE <em class="replaceable"><code>attribute_name</code></em> TO <em class="replaceable"><code>new_attribute_name</code></em> [ CASCADE | RESTRICT ]
ALTER TYPE <em class="replaceable"><code>name</code></em> <em class="replaceable"><code>action</code></em> [, ... ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> ADD VALUE [ IF NOT EXISTS ] <em class="replaceable"><code>nouvelle_valeur_enumérée</code></em> [ { BEFORE | AFTER } <em class="replaceable"><code>valeur_enumérée</code></em> ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> ADD VALUE [ IF NOT EXISTS ] <em class="replaceable"><code>nouvelle_valeur_enum</code></em> [ { BEFORE | AFTER } <em class="replaceable"><code>valeur_enum_voisine</code></em> ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> RENAME VALUE <em class="replaceable"><code>valeur_enum_existante</code></em> TO <em class="replaceable"><code>nouvelle_valeur_enum</code></em>
ALTER TYPE <em class="replaceable"><code>name</code></em> SET ( <em class="replaceable"><code>property</code></em> = <em class="replaceable"><code>value</code></em> [, ... ] )

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie de :</span>

    ADD ATTRIBUTE <em class="replaceable"><code>nom_attribut</code></em> <em class="replaceable"><code>type_de_donnée</code></em> [ COLLATE <em class="replaceable"><code>collationnement</code></em> ] [ CASCADE | RESTRICT ]
    DROP ATTRIBUTE [ IF EXISTS ] <em class="replaceable"><code>nom_attribut</code></em> [ CASCADE | RESTRICT ]
    ALTER ATTRIBUTE <em class="replaceable"><code>nom_attribut</code></em> [ SET DATA ] TYPE <em class="replaceable"><code>type_de_donnée</code></em> [ COLLATE <em class="replaceable"><code>collationnement</code></em> ] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.42.5" }

<div class="pgContent"><p>
   <code class="command">ALTER TYPE</code> modifie la définition d'un type existant. Les
   variantes suivantes existent :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">OWNER</code></span></dt><dd><p>
       Cette forme change le propriétaire du type.
      </p></dd><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
       Cette forme change le nom du type.
      </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
       Cette forme déplace le type dans un autre schéma.
      </p></dd><dt><span class="term"><code class="literal">RENAME ATTRIBUTE</code></span></dt><dd><p>
       Cette forme n'est seulement utilisable que sur des types composites.
       Elle change le nom d'un attribut individuel du type.
      </p></dd><dt><span class="term"><code class="literal">ADD ATTRIBUTE</code></span></dt><dd><p>
       Cette forme ajoute un nouvel attribut à un type composite, en utilisant
       la même syntaxe que <a class="link" href="sql-createtype.html" title="CREATE TYPE"><code class="command">CREATE
       TYPE</code></a>.
      </p></dd><dt><span class="term"><code class="literal">DROP ATTRIBUTE [ IF EXISTS ]</code></span></dt><dd><p>
       Cette forme supprime un attribut d'un type composite. Si <code class="literal">IF
       EXISTS</code> est précisé et que l'attribut n'existe pas, aucune
       erreur n'est renvoyée. Dans ce cas, un avertissement est affichée à la
       place.
      </p></dd><dt><span class="term"><code class="literal">ALTER ATTRIBUTE ... SET DATA TYPE</code></span></dt><dd><p>
       Cette forme change le type d'un attribut d'un type composite.
      </p></dd><dt><span class="term"><code class="literal">ADD VALUE [ IF NOT EXISTS ] [ BEFORE | AFTER ]</code></span></dt><dd><p>
       Cette forme ajoute une valeur à une énumération. L'emplacement de la
       nouvelle valeur dans l'énumération peut être spécifié comme étant avant
       (<code class="literal">BEFORE</code>) ou après (<code class="literal">AFTER</code>) une des
       valeurs existantes. Dans le cas contraire, le nouvel élément est ajouté à
       la fin de la liste de valeurs.
      </p><p>
       Si <code class="literal">IF NOT EXISTS</code> est précisé, l'existence d'une valeur
       de même nom ne constitue par une erreur : un message d'avertissement
       sera envoyé mais aucune action ne sera prise. Dans le cas contraire, une
       erreur est renvoyée si la nouvelle valeur est déjà présente.
      </p></dd><dt><span class="term"><code class="literal">RENAME VALUE</code></span></dt><dd><p>
       Renomme une valeur d'un type énumération. La place de la valeur dans
       l'ordre de l'énumération n'est pas affecté. Une erreur sera renvoyée si
       la valeur spécifiée n'est pas présente ou si le nouveau nom est déjà
       présent.
      </p></dd><dt><span class="term">
      <code class="literal">SET ( <em class="replaceable"><code>propriété</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )</code>
     </span></dt><dd><p>
       Cette forme est applicable seulement sur les types de base. Elle permet
       l'ajustement d'un sous-ensemble des propriétés de type de base qui
       peuvent être définies dans  <code class="command">CREATE TYPE</code>. Ces
       propriétés peuvent être modifiées spécifiquement :

       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">RECEIVE</code> peut se voir affecter le nom d'une fonction
          d'entrée binaire ou <code class="literal">NONE</code> pour supprimer la fonction
          d'entrée binaire du type. L'utilisation de cette option requiert
          l'attribut <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">SEND</code> peut se voir affecter le nom d'une fonction de
          sortie binaire ou <code class="literal">NONE</code> pour supprimer la fonction
          de sortie binaire du type. L'utilisation de cette option requiert
          l'attribut <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">TYPMOD_IN</code> peut se voir affecter le nom d'une
          fonction de modificateur d'entrée du type ou <code class="literal">NONE</code>
          pour supprimer la fonction de modificateur d'entrée du type.
          L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">TYPMOD_OUT</code> peut se voir affecter le nom d'une
          fonction de modificateur de sortie du type ou <code class="literal">NONE</code>
          pour supprimer la fonction de modificateur de sortie du type.
          L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">ANALYZE</code> peut se voir affecter le nom d'une fonction
          de récupération des statistique pour ce type ou
          <code class="literal">NONE</code> pour supprimer la fonction de récupération des
          statistiques L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">SUBSCRIPT</code> peut être initialisé avec le nom d'une
          fonction de gestion d'indices spécifique au type, ou
          <code class="literal">NONE</code> pour supprimer la fonction de gestion
          d'indices du type. Utiliser cette fonction nécessite l'attribut de
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">STORAGE</code><a id="id-1.9.3.42.5.2.2.10.2.1.2.7.1.2" class="indexterm"></a>
          Peut être affecté à <code class="literal">plain</code>,
          <code class="literal">extended</code>, <code class="literal">external</code> ou
          <code class="literal">main</code> (voir <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a> pour
          plus d'informations sur ce que cela signifie). Cependant, passer de
          <code class="literal">plain</code> à un autre paramètre nécessite l'attribut
          <code class="literal">SUPERUSER</code> (car cela demande que toutes les
          fonctions de type C soient prêtes pour TOAST), et passer à
          <code class="literal">plain</code> depuis un autre paramétrage n'est pas
          autorisé du tout (car des valeurs de type TOAST peuvent déjà être
          contenues dans la base de données). Notez que modifier cette option ne
          modifie pas d'elle même les données stockées, elle permet juste de
          modifier la stratégie TOAST par défaut pour les colonnes de tables
          créées dans le futur. Voir <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a> pour
          changer la stratégie TOAST pour des colonnes d'une table existante.
         </p></li></ul></div><p>

       Voir <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a> pour plus de détail sur ces
       propriétés de type. Notez qu'une modification sur les propriétés de type
       de base sera propagée automatiquement sur les domaines basés sur ce type
       si cela s'avère nécessaire.
      </p></dd></dl></div><p>
  </p><p>
   Les actions <code class="literal">ADD ATTRIBUTE</code>, <code class="literal">DROP
   ATTRIBUTE</code>, et <code class="literal">ALTER ATTRIBUTE</code> peuvent être
   combinées dans une liste de modifications multiples à appliquer en parallèle.
   Il est ainsi possible d'ajouter et/ou modifier plusieurs attributs par une
   seule et même commande.
  </p><p>
   Seul le propriétaire du type peut utiliser <code class="command">ALTER TYPE</code>.
   Pour modifier le schéma d'un type, le droit <code class="literal">CREATE</code> sur le
   nouveau schéma est requis.  Pour modifier le propriétaire, vous devez être
   capable d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle
   propriétaire et ce rôle doit avoir
   le droit <code class="literal">CREATE</code> sur le schéma du type (ces restrictions
   assurent que la modification du propriétaire ne va pas au-delà de ce qui est
   possible par la suppression et la recréation du type ; toutefois, un
   superutilisateur peut modifier le propriétaire de n'importe quel type).
   Pour ajouter un attribut ou pour modifier le type d'un attribut, vous devez
   aussi avoir le droit <code class="literal">USAGE</code> sur le type de données de la
   colonne.
  </p></div>

## Paramètres { id="id-1.9.3.42.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom du type à modifier (éventuellement qualifié du nom du schéma).
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
       Le nom du nouveau propriétaire du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_attribut</code></em></span></dt><dd><p>
       Le nom de l'attribut à ajouter, modifier ou supprimer.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_attribute</code></em></span></dt><dd><p>
       Le nouveau nom de l'attribut à renommer.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_de_donnée</code></em></span></dt><dd><p>
       Le type de donnée pour l'attribut à ajouter ou modifier.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_valeur_enumérée</code></em></span></dt><dd><p>
       La nouvelle valeur à ajouter à la liste d'un type, ou le nouveau nom à
       donner à une valeur existante. Comme pour tous les littéraux, la
       valeur devra être délimitée par des guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeur_enumérée_voisine</code></em></span></dt><dd><p>
       La valeur existante d'une énumération par rapport à laquelle la nouvelle
       valeur doit être ajoutée (permet de déterminer l'ordre de tri du type
       énuméré). Comme pour tous les littéraux, la valeur existante devra être
       délimitée par des guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeur_enum_existante</code></em></span></dt><dd><p>
       La valeur existante de l'énumération qui doit être renommée.  Comme
       toutes les littéraux d'énumération, elle doit être délimitée par des
       guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>property</code></em></span></dt><dd><p>
       Le nom de la propriété du type à modifier ; voir ci-dessus pour les
       valeurs possibles.
      </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
       Propage automatiquement les opération sur les tables typées du type étant
       modifié, ainsi que leur descendants.
      </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
       Refuse les opérations si le type étant modifié est le type d'une table
       typée. C'est le comportement par défaut.
      </p></dd></dl></div><p>
  </p></div>

## Notes { id="id-1.9.3.42.7" }

<div class="pgContent"><p>
   Si <code class="command">ALTER TYPE ... ADD VALUE</code> (la forme qui ajoute une
   nouvelle valeur à un type énuméré) est exécuté à l'intérieur d'un bloc
   transactionnel, la nouvelle valeur ne peut être utilisée qu'à partir d'après
   la validation de la transaction.
  </p><p>
   Les comparaisons faisant intervenir une valeur ajoutée à postériori peuvent
   quelquefois s'avérer plus lentes que celles portant uniquement sur les
   valeurs originales d'un type énuméré. Ce ralentissement ne devrait toutefois
   intervenir que si la position de la nouvelle valeur a été spécifiée en
   utilisant les options <code class="literal">BEFORE</code> ou <code class="literal">AFTER</code>,
   au lieu d'insérer la nouvelle valeur en fin de liste. Ce ralentissement peut
   également se produire, bien que la nouvelle valeur ait été insérée en fin
   d'énumération, en cas de <span class="quote">« <span class="quote">bouclage</span> »</span> du compteur des OID depuis
   la création du type énuméré. Le ralentissement est généralement peu
   significatif ; mais s'il s'avère important, il est toujours possible de
   retrouver les performances optimales par une suppression / recréation du type
   énuméré, ou encore par sauvegarde et rechargement de la base.
  </p></div>

## Exemples { id="id-1.9.3.42.8" }

<div class="pgContent"><p>
   Pour renommer un type de données :
   </p></div>

```sql
ALTER TYPE courrier_electronique RENAME TO courriel;
   
```

<div class="pgContent"><p>
  </p><p>
   Donner la propriété du type <code class="literal">courriel</code> à
   <code class="literal">joe</code> :
   </p></div>

```sql
ALTER TYPE courriel OWNER TO joe;
```

<div class="pgContent"><p>
  </p><p>
   Changer le schéma du type <code class="literal">courriel</code> en
   <code class="literal">clients</code> :
   </p></div>

```sql
ALTER TYPE courriel SET SCHEMA clients;
```

<div class="pgContent"><p>
  </p><p>
   Ajouter un nouvel attribut à un type composite :
</p></div>

```sql
ALTER TYPE compfoo ADD ATTRIBUTE f3 int;
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une nouvelle valeur à une énumération, en spécifiant sa position de
   tri :
   </p></div>

```sql
ALTER TYPE colors ADD VALUE 'orange' AFTER 'red';
   
```

<div class="pgContent"><p>
  </p><p>
   Pour renommer une valeur d'une énumération :
   </p></div>

```sql
ALTER TYPE colors RENAME VALUE 'purple' TO 'mauve';
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une fonction I/O binaire pour un type existant :
   </p></div>

```sql
CREATE FUNCTION mytypesend(mytype) RETURNS bytea ...;
CREATE FUNCTION mytyperecv(internal, oid, integer) RETURNS mytype ...;
ALTER TYPE mytype SET (
    SEND = mytypesend,
    RECEIVE = mytyperecv
);
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.42.9" }

<div class="pgContent"><p>
   Les variantes permettant d'ajouter et supprimer un attribut font partie du
   standard <acronym class="acronym">SQL</acronym> ; les autres variantes sont des
   extensions spécifiques à <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-ALTERTYPE-SEE-ALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>, <a class="xref" href="sql-droptype.html" title="DROP TYPE"><span class="refentrytitle">DROP TYPE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altertrigger.html" title="ALTER TRIGGER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER TRIGGER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altertype.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteruser.html" title="ALTER USER">ALTER USER <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-altertype.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_type.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
