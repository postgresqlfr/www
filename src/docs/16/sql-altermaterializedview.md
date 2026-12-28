---
title: "ALTER MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altermaterializedview.html">18</a> / <a href="../17/sql-altermaterializedview.html">17</a> / <strong>16</strong> / <a href="../15/sql-altermaterializedview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterlargeobject.html" title="ALTER LARGE OBJECT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER LARGE OBJECT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altermaterializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteroperator.html" title="ALTER OPERATOR">ALTER OPERATOR <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.19.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER MATERIALIZED VIEW</span>

<div class="pgContent"><p>ALTER MATERIALIZED VIEW — modifier la définition d'une vue matérialisée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    <em class="replaceable"><code>action</code></em> [, ... ]
ALTER MATERIALIZED VIEW <em class="replaceable"><code>nom</code></em>
    [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER MATERIALIZED VIEW ALL IN TABLESPACE <em class="replaceable"><code>nom</code></em> [ OWNED BY <em class="replaceable"><code>nom_rôle</code></em> [, ... ] ]
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em> [ NOWAIT ]

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie
de :</span>

    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET STATISTICS <em class="replaceable"><code>integer</code></em>
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET ( <em class="replaceable"><code>option_colonne</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> RESET ( <em class="replaceable"><code>option_colonne</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>column_name</code></em> SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET COMPRESSION <em class="replaceable"><code>méthode_compression</code></em>
    CLUSTER ON <em class="replaceable"><code>nom_index</code></em>
    SET WITHOUT CLUSTER
    SET ACCESS METHOD <em class="replaceable"><code>nouvelle_méthode_accès</code></em>
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em>
    SET ( <em class="replaceable"><code>paramètre_stockage</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
    RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.19.5" }

<div class="pgContent"><p>
   <code class="command">ALTER MATERIALIZED VIEW</code> modifie les différentes propriétés
   d'une vue matérialisée existante.
  </p><p>
   Vous devez être le propriétaire d'une vue matérialisée pour utiliser
   <code class="command">ALTER MATERIALIZED VIEW</code>. Pour changer le schéma d'une vue
   matérialisée, vous devez aussi avoir le droit <code class="literal">CREATE</code> sur
   le nouveau schéma.
   Pour modifier le propriétaire, vous devez être capavle d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la vue
   matérialisée.
   (Ces restrictions assurent que la modification du propriétaire ne vous permet
   pas plus que ce que vous pourriez faire en supprimant puis récréant la vue
   matérialisée. Néanmoins, un superutilisateur peut modifier le propriétaire
   d'une vue.)
  </p><p>
   Les différentes formes et actions disponibles pour <code class="command">ALTER
   MATERIALIZED VIEW</code> sont un sous-ensemble de celles disponibles pour
   <code class="command">ALTER TABLE</code>, et ont la même signification quand elles sont
   utilisées pour les vues matérialisées. Pour plus de détails, voir les
   descriptions sur <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
   TABLE</code></a>.
  </p></div>

## Paramètrs { id="id-1.9.3.19.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom, potentiellement qualifié du nom du schéma, d'une vue matérialisée
      existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Nom d'une colonne déjà existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Nom de l'extension dont dépend la vue matérialisée (ou dont elle ne dépend
      plus si le mot-clé <code class="literal">NO</code> est ajouté). Une vue matérialisée
      dépendante d'une extension est automatiquement supprimée quand l'extension
      est supprimée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span></dt><dd><p>
      Nouveau nom d'une colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Nom utilisateur du nouveau propriétaire de la vue matérialisée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Nouveau nom de la vue matérialisée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Nouveau schéma de la vue matérialisée.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.19.7" }

<div class="pgContent"><p>
   Renommer la vue matérialisée <code class="literal">truc</code> en
   <code class="literal">chose</code> :
   </p></div>

```sql
ALTER MATERIALIZED VIEW truc RENAME TO chose;
   
```

## Compatibilité { id="id-1.9.3.19.8" }

<div class="pgContent"><p>
   <code class="command">ALTER MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.19.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="refentrytitle">REFRESH MATERIALIZED VIEW</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterlargeobject.html" title="ALTER LARGE OBJECT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER LARGE OBJECT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-altermaterializedview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteroperator.html" title="ALTER OPERATOR">ALTER OPERATOR <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-altermaterializedview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_materialized_view.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
