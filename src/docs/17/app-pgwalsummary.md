---
title: "pg_walsummary"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_walsummary</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgwalsummary.html">18</a> / <strong>17</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgwaldump.html" title="pg_waldump">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-postgres.html" title="postgres">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_waldump</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">postgres</span></td></tr></table></div><a id="APP-PGWALSUMMARY"></a><div class="titlepage"></div><a id="id-1.9.5.15.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_walsummary</span></span>

<div class="pgContent"><p>pg_walsummary — Afficher le contenu des fichiers résumés de WAL</p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.15.4.1"><code class="command">pg_walsummary</code> [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>fichier</code></em>...]</p></div></div>

## Description { id="id-1.9.5.15.5" }

<div class="pgContent"><p>
   <span class="application">pg_walsummary</span> est utilisé pour afficher le
   contenu des fichiers de résumé de WAL. Ces fichiers binaires sont placés
   dans le sous-répertoire <code class="literal">pg_wal/summaries</code> du répertoire
   principal des données, et peuvent être convertis en texte en utilisant
   cet outil. Ce n'est pas fréquemment utile car les fichiers de résumé
   de WAL existent principalement pour la
   <a class="link" href="continuous-archiving.html#BACKUP-INCREMENTAL-BACKUP" title="25.3.3. Réaliser une sauvegarde incrémentale">sauvegarde incrémentale</a>,
   mais cela pourrait être utile pour du débugage.
  </p><p>
   Un fichier de résumé de WAL est indexé par l'OID du tablespace, l'OID
   de la relation et le type de relation. Pour chaque type, il enregistre
   la liste des blocs qui ont été modifiés dans l'intervalle résumé de ce
   fichier. Il peut aussi enregistrer une limite de bloc, qui vaut 0 si
   le fichier de ce type de relation a été créé ou tronqué dans l'intervalle
   adéquat de WAL. Sinon il vaut la longueur la plus courte à laquelle le
   fichier de ce type de relation a été tronqué. Si le fichier de ce type de
   relation n'a pas été créé, supprime ou tronqué dans l'intervalle adéquat de
   WAL, le bloc limite est indéfini ou infini, et ne sera pas affiché par cet
   outil.
  </p></div>

## Options { id="id-1.9.5.15.6" }

<div class="pgContent"><p>
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-i</code><br /></span><span class="term"><code class="option">--individual</code></span></dt><dd><p>
        Par défaut, <code class="literal">pg_walsummary</code> affiche une ligne de
        sortie pour chaque intervalle de un ou plusieurs blocs consécutifs
        modifiés. Ceci peut rendre la sortie bien plus courte car une relation
        où tous les blocs de 0 à 999 ont été modifiés produira une ligne en
        sortie, plutôt que 1000 lignes séparées. Cette option réclame une
        ligne séparée de sortie pour chaque bloc modifié.
       </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
        N'affiche rien en sortie, sauf en cas d'erreurs. Ceci peut être utile
        quand vous avez besoin de savoir si un fichier résumé de WAL peut
        être analysé avec succès, mais que vous n'avez aucun intérêt dans son
        contenu.
       </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
        Affiche la version, puis quitte.
       </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_walsummary</span>, puis quitte.
       </p></dd></dl></div><p>
   </p></div>

## Environnement { id="id-1.9.5.15.7" }

<div class="pgContent"><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser, ou non, la couleur pour les messages de diagnostic. Les valeurs
   acceptées sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div>

## Voir aussi { id="id-1.9.5.15.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a>, <a class="xref" href="app-pgcombinebackup.html" title="pg_combinebackup"><span class="refentrytitle"><span class="application">pg_combinebackup</span></span></a></span></div>
