---
title: "ALTER OPERATOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alteroperator.html">18</a> / <strong>17</strong> / <a href="../16/sql-alteroperator.html">16</a> / <a href="../15/sql-alteroperator.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER MATERIALIZED VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alteroperator.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS">ALTER OPERATOR CLASS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTEROPERATOR"></a><div class="titlepage"></div><a id="id-1.9.3.20.1" class="indexterm"></a></div>

## <span class="refentrytitle" id="SQL-ALTEROPERATOR-TITLE">ALTER OPERATOR</span>

<div class="pgContent"><p>ALTER OPERATOR — Modifier la définition d'un opérateur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET SCHEMA <em class="replaceable"><code>nouveau_schema</code></em>

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET ( {  RESTRICT = { <em class="replaceable"><code>proc_res</code></em> | NONE }
           | JOIN = { <em class="replaceable"><code>proc_join</code></em> | NONE }
           | COMMUTATOR = <em class="replaceable"><code>op_com</code></em>
           | NEGATOR = <em class="replaceable"><code>op_neg</code></em>
           | HASHES
           | MERGES
          } [, ... ] )</pre></div>

## Description { id="id-1.9.3.20.5" }

<div class="pgContent"><p>
   <code class="command">ALTER OPERATOR</code> modifie la définition d'un opérateur.
  </p><p>
   Seul le propriétaire de l'opérateur peut utiliser <code class="command">ALTER
   OPERATOR</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de l'opérateur.
   Ces
   restrictions assurent que la modification du propriétaire produise le même
   résultat que la suppression et la re-création de l'opérateur ;
   néanmoins, un superutilisateur peut modifier le propriétaire de n'importe
   quel opérateur.
  </p></div>

## Paramètres { id="id-1.9.3.20.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'opérateur (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em></span></dt><dd><p>
      Le type de données de l'opérande gauche de l'opérateur ;
      <code class="literal">NONE</code> si l'opérateur n'a pas d'opérande gauche.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
      Le type de données de l'opérande droit de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>proc_res</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de restriction pour cet
      opérateur ; écrire NONE pour supprimer cet estimateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>join_proc</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de jointure pour cet
      opérateur ; écrire NONE pour supprimer cet estimateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_com</code></em></span></dt><dd><p>
      Le commutateur de cet opérateur. Peut seulement être modifié si
      l'opérateur n'a pas de commutateur existant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_neg</code></em></span></dt><dd><p>
      La négation de l'opérateur. Peut seulement être modifié si l'opérateur
      n'a pas de naégation existante.
     </p></dd><dt><span class="term"><code class="literal">HASHES</code></span></dt><dd><p>
      Précise si cette opérateur peut supporter une jointure par hachage.
      Peut seulement être activé, mais pas désactivé.
     </p></dd><dt><span class="term"><code class="literal">MERGES</code></span></dt><dd><p>
      Précise si cette opérateur peut supporter une jointure par assemblage.
      Peut seulement être activé, mais pas désactivé.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.20.7" }

<div class="pgContent"><p>
   Référez-vous à <a class="xref" href="xoper.html" title="36.14. Opérateurs définis par l'utilisateur">Section 36.14</a> et
   <a class="xref" href="xoper-optimization.html" title="36.15. Informations sur l'optimisation d'un opérateur">Section 36.15</a> pour plus d'informations.
  </p><p>
   Comme les commutateurs arrivent par paires, chacun étant le commutateur de
   l'autre, <code class="literal">ALTER OPERATOR SET COMMUTATOR</code> va aussi
   configurer le commutateur de <em class="replaceable"><code>op_com</code></em> pour être le commutateur cible. De
   la même façon, <code class="literal">ALTER OPERATOR SET NEGATOR</code> configurera
   aussi le négatif de <em class="replaceable"><code>op_neg</code></em>
   comme opérateur cible. De ce fait, vous devez être le propriétaire de
   l'opérateur commutateur ou négateur, ainsi que de l'opérateur cible.
  </p></div>

## Exemples { id="id-1.9.3.20.8" }

<div class="pgContent"><p>
   Modifier le propriétaire d'un opérateur personnalisé <code class="literal">a @@
   b</code> pour le type <code class="type">text</code> :
   </p></div>

```sql
ALTER OPERATOR @@ (text, text) OWNER TO joe;
```

<div class="pgContent"><p>
  </p><p>
   Modifier les fonctions de sélectivité de restriction et de jointure pour un
   opérateur personnalisé <code class="literal">a &amp;&amp; b</code> pour le type
   <code class="type">int[]</code> ::
   </p></div>

```sql
ALTER OPERATOR && (int[], int[]) SET (RESTRICT = _int_contsel, JOIN = _int_contjoinsel);
```

<div class="pgContent"><p>
  </p><p>
   Mark the <code class="literal">&amp;&amp;</code> operator as being its own
   commutator:
</p></div>

```sql
ALTER OPERATOR && (int[], int[]) SET (COMMUTATOR = &&);
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.20.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instructions <code class="command">ALTER OPERATOR</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.20.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="refentrytitle">CREATE OPERATOR</span></a>, <a class="xref" href="sql-dropoperator.html" title="DROP OPERATOR"><span class="refentrytitle">DROP OPERATOR</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER MATERIALIZED VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alteroperator.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS">ALTER OPERATOR CLASS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-alteroperator.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_operator.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
