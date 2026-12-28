---
title: "ALTER STATISTICS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER STATISTICS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterstatistics.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterstatistics.html">16</a> / <a href="../15/sql-alterstatistics.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterserver.html" title="ALTER SERVER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SERVER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterstatistics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION">ALTER SUBSCRIPTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERSTATISTICS"></a><div class="titlepage"></div><a id="id-1.9.3.32.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER STATISTICS</span>

<div class="pgContent"><p>ALTER STATISTICS — 
   Modifier la définition d'un objet statistique étendu
  </p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER STATISTICS <em class="replaceable"><code>name</code></em> SET STATISTICS { <em class="replaceable"><code>nouvelle_cible</code></em> | DEFAULT }
  </pre></div>

## Description { id="id-1.9.3.32.5" }

<div class="pgContent"><p>
   <code class="command">ALTER STATISTICS</code> change les paramètres d'un objet
   statistiques étendu existant. Tous les paramètres qui n'ont pas été
   spécifiquement positionnés dans la commande <code class="command">ALTER
   STATISTICS</code> conservent leurs précédentes valeurs.
  </p><p>
   Vous devez être propriétaire de l'objet statistique pour pouvoir utiliser
   <code class="command">ALTER STATISTICS</code>. Pour changer le schéma d'un objet
   statistiques, vous devez également avoir le droit <code class="literal">CREATE</code>
   sur le nouveau schéma. Pour modifier le propriétaire, vous devez être capable
   d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et
   ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma d'un objet
   statistique. (Ces restrictions assurent que la modification du propriétaire
   ne fasse rien que vous ne pourriez faire en supprimant et recréant l'objet
   statistiques. Néanmoins, un superutilisateur peut de toute façon modifier
   le propriétaire de n'importe quel objet statistique.)
  </p></div>

## Paramètres { id="id-1.9.3.32.6" }

<div class="pgContent"><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom (éventuellement qualifié du nom du schéma) de l'objet statistique
       devant être modifié.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
       Le nom d'utilisateur du nouveau propriétaire de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_cible</code></em></span></dt><dd><p>
       La cible de la récupération de statistiques pour cet objet lors des
       prochaines opérations <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>.  La cible est
       contenue dans l'intervalle 0 à 10000. Sinon, configurez la à
       <code class="literal">DEFAULT</code>
       pour revenir à l'utilisation de la cible statistique par défaut
       du système (<a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>).
       (La configurer à -1 est l'ancienne façon d'obtenir le même
       résultat.) Pour plus d'informations sur
       l'utilisation des statistiques par l'optimiseur de
       <span class="productname">PostgreSQL</span>, référez-vous à <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p></dd></dl></div><p>
  </p></div>

## Compatibilité { id="id-1.9.3.32.7" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">ALTER STATISTICS</code> dans le standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.32.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a>, <a class="xref" href="sql-dropstatistics.html" title="DROP STATISTICS"><span class="refentrytitle">DROP STATISTICS</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterserver.html" title="ALTER SERVER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SERVER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterstatistics.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION">ALTER SUBSCRIPTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-alterstatistics.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_statistics.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
