---
title: "ALTER VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterview.html">18</a> / <a href="../17/sql-alterview.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterusermapping.html" title="ALTER USER MAPPING"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER USER MAPPING</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-analyze.html" title="ANALYZE">ANALYZE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.45.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER VIEW</span>

<div class="pgContent"><p>ALTER VIEW — modifier la définition d'une vue</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET DEFAULT <em class="replaceable"><code>expression</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP DEFAULT
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>name</code></em> RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>nom_option</code></em> [= <em class="replaceable"><code>valeur_option</code></em>] [, ... ] )
ALTER VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> RESET ( <em class="replaceable"><code>nom_option</code></em> [, ... ] )</pre></div>

## Description { id="id-1.9.3.45.5" }

<div class="pgContent"><p>
   <code class="command">ALTER VIEW</code> modifie différentes propriétés d'une vue. Si
   vous voulez modifier la requête définissant la vue, utilisez <code class="command">CREATE
   OR REPLACE VIEW</code>.)
  </p><p>
   Vous devez être le propriétaire de la vue pour utiliser <code class="command">ALTER
   VIEW</code>. Pour modifier le schéma d'une vue, vous devez aussi avoir le
   droit <code class="literal">CREATE</code> sur le nouveau schéma. Pour modifier le
   propriétaire, vous devez être capable d'utiliser <code class="literal">SET ROLE</code>
   vers le nouveau rôle propriétaire,
   et ce rôle doit avoir le droit <code class="literal">CREATE</code>
   sur le schéma de la vue. Ces restrictions permettent de s'assurer que le
   changement de propriétaire ne fera pas plus que ce que vous pourriez faire en
   supprimant et en recréant la vue. Néanmoins, un superutilisateur peut
   changer le propriétaire de n'importe quelle vue.
  </p></div>

## Paramètres { id="id-1.9.3.45.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la vue (pouvant être qualifié du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Nom de la colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span></dt><dd><p>
      NOuveau nom de la colonne existante.
     </p></dd><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie par d'erreur si la vue n'existe pas. Seul un message
      d'avertissement est renvoyé dans ce cas.
     </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span></dt><dd><p>
      Ces formes ajoutent ou suppriment la valeur par défaut pour une colonne.
      La valeur par défaut d'une colonne de la vue est substituée dans toute
      commande <code class="command">INSERT</code> ou <code class="command">UPDATE</code> dont la
      vue est la cible, avant d'appliquer les règles et triggers de la vue. Le
      comportement par défaut de la vue prendra précédence sur toute valeur par
      défaut à partir des relations sous-jacentes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Nom utilisateur du nouveau propriétaire de la vue.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Nouveau nom de la vue.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Nouveau schéma de la vue.
     </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>nom_option</code></em> [= <em class="replaceable"><code>valeur_option</code></em>] [, ... ] )</code><br /></span><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>nom_option</code></em> [, ... ] )</code></span></dt><dd><p>
      Configure ou annule la configuration d'une option d'une vue. Les options
      actuellement supportées sont :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">check_option</code> (<code class="type">enum</code>)</span></dt><dd><p>
          Modifie l'option de vérification d'une valeur. Les valeurs autorisées
          sont <code class="literal">local</code> et <code class="literal">cascaded</code>.
         </p></dd><dt><span class="term"><code class="literal">security_barrier</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Modifie la propriété security_barrier de la vue. Il s'agit d'une
          valeur booléenne, <code class="literal">true</code> ou <code class="literal">false</code>.
         </p></dd><dt><span class="term"><code class="literal">security_invoker</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Modifie la propriété security-invoker de la vue. Il s'agit d'une
          valeur booléenne, <code class="literal">true</code> ou <code class="literal">false</code>.
         </p></dd></dl></div><p>
      </p></dd></dl></div></div>

## Notes { id="id-1.9.3.45.7" }

<div class="pgContent"><p>
   Pour des raisons historiques, <code class="command">ALTER TABLE</code> peut aussi être
   utilisé avec des vues ; mais seules les variantes de <code class="command">ALTER
   TABLE</code> qui sont acceptées avec les vues sont équivalentes à celles
   affichées ci-dessus.
  </p></div>

## Exemples { id="id-1.9.3.45.8" }

<div class="pgContent"><p>
   Pour renommer la vue <code class="literal">foo</code> en <code class="literal">bar</code> :
</p></div>

```sql
ALTER VIEW foo RENAME TO bar;
  
```

<div class="pgContent"><p>
 </p><p>
  Pour attacher une valeur par défaut à une colonne dans une vue
  modifiable :
  </p></div>

```sql
CREATE TABLE table_base (id int, ts timestamptz);
CREATE VIEW une_view AS SELECT * FROM table_base;
ALTER VIEW une_view ALTER COLUMN ts SET DEFAULT now();
INSERT INTO table_base(id) VALUES(1);  -- ts recevra une valeur NULL
INSERT INTO une_view(id) VALUES(2);  -- ts recevra l'heure courante
  
```

<div class="pgContent"><p>
 </p></div>

## Compatibilité { id="id-1.9.3.45.9" }

<div class="pgContent"><p>
  <code class="command">ALTER VIEW</code> est une extensions
  <span class="productname">PostgreSQL</span> du standard SQL.
 </p></div>

## Voir aussi { id="id-1.9.3.45.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a>, <a class="xref" href="sql-dropview.html" title="DROP VIEW"><span class="refentrytitle">DROP VIEW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterusermapping.html" title="ALTER USER MAPPING"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER USER MAPPING</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-alterview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-analyze.html" title="ANALYZE">ANALYZE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-alterview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_view.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
