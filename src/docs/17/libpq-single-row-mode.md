---
title: "32.6. Récupérer le résultats des requêtes par morceau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Récupérer le résultats des requêtes par morceau</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-single-row-mode.html">18</a> / <strong>17</strong> / <a href="../16/libpq-single-row-mode.html">16</a> / <a href="../15/libpq-single-row-mode.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d'exécution">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.5. Mode pipeline </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.7. Annuler des requêtes en cours d'exécution</td></tr></table></div></div>

## 32\.6\. Récupérer le résultats des requêtes par morceau { id="LIBPQ-SINGLE-ROW-MODE" }

<div class="pgContent"><a id="id-1.7.3.13.2" class="indexterm"></a><a id="id-1.7.3.13.3" class="indexterm"></a><p>
   D'habitude, <span class="application">libpq</span> récupère le résultat complet
   d'une commande SQL et la renvoie à l'application sous la forme d'une seule
   structure <code class="structname">PGresult</code>. Ce peut être impraticable
   pour les commandes renvoyant un grand nombre de lignes. Dans
   de tels cas, les applications peuvent utiliser
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> et <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> dans
   le <em class="firstterm">mode ligne-à-ligne</em> ou le <em class="firstterm">mode
   par morceau</em>. Dans ces modes, les lignes du
   résultat sont renvoyées à l'application dès qu'elles sont reçues du serveur,
   une à la fois pour le mode ligne simple ou en groupes pour le mode par
   morceau.
  </p><p>
   Pour entrer dans un de ces modes, appelez
   <a class="xref" href="libpq-single-row-mode.html#LIBPQ-PQSETSINGLEROWMODE">
      <code class="function">PQsetSingleRowMode</code>
      
     </a> ou <a class="xref" href="libpq-single-row-mode.html#LIBPQ-PQSETCHUNKEDROWSMODE"><code class="function">PQsetChunkedRowsMode</code></a> immédiatement après un appel
   réussi à <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> (ou une fonction similaire).
   Cette sélection de mode ne fonctionne que pour la requête en cours
   d'exécution. Puis appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> de façon répétée,
   jusqu'à ce qu'elle renvoie NULL, comme documenté dans <a class="xref" href="libpq-async.html" title="32.4. Traitement des commandes asynchrones">Section 32.4</a>. Si la requête renvoie des lignes, elles sont renvoyées
   en tant qu'un ou plusieurs objets <code class="structname">PGresult</code>, qui ressemblent
   à des résultats de requêtes standards en dehors du fait qu'elles ont le code
   de statut <code class="literal">PGRES_SINGLE_TUPLE</code> pour le mode ligne simple ou
   <code class="literal">PGRES_TUPLES_CHUNK</code> pour le mode par morceau au lieu de
   <code class="literal">PGRES_TUPLES_OK</code>. Il y a exactement une ligne de résultat
   dans chaque objet <code class="literal">PGRES_SINGLE_TUPLE</code> alors qu'un objet
   <code class="literal">PGRES_TUPLES_CHUNK</code> contient au moins une ligne mais pas
   plus du nombre spécifié de lignes par morceau. Après la
   dernière ligne, ou immédiatement
   si la requête ne renvoie aucune ligne, un objet à zéro ligne avec le statut
   <code class="literal">PGRES_TUPLES_OK</code> est renvoyé ; c'est le signal
   qu'aucune autre ligne ne va arriver. (Notez cependant qu'il est toujours
   nécessaire de continuer à appeler <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> jusqu'à
   ce qu'elle renvoie NULL.) Tous les objets <code class="structname">PGresult</code>
   contiendront les mêmes données de description de lignes (noms de colonnes,
   types, etc.) qu'un objet <code class="structname">PGresult</code> standard aurait
   pour cette requête. Chaque objet doit être libéré avec la fonction
   <a class="xref" href="libpq-exec.html#LIBPQ-PQCLEAR"><code class="function">PQclear</code></a> comme d'ordinaire.
  </p><p>
   Lors de l'utilisation du mode pipeline, le mode single-row or chunked doit être activé
   pour chaque requête dans le pipeline avant de récupérer les résultats pour
   cette requête avec <code class="function">PQgetResult</code>. Voir <a class="xref" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline">Section 32.5</a> pour plus d' informations.
  </p><p>
   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSETCHUNKEDROWSMODE"><span class="term"><code class="function">PQsetChunkedRowsMode</code><a id="id-1.7.3.13.7.1.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETCHUNKEDROWSMODE" class="id_link">#</a></dt><dd><p>
       Sélectionne le mode par morceau pour la requête en cours d'exécution.

</p><pre class="synopsis">
int PQsetChunkedRowsMode(PGconn *conn, int chunkSize);
</pre><p>
      </p><p>
       Cette fonction est similaire à
       <a class="xref" href="libpq-single-row-mode.html#LIBPQ-PQSETSINGLEROWMODE">
      <code class="function">PQsetSingleRowMode</code>
      
     </a>, sauf qu'elle demande une
       récupération d'au plus <em class="replaceable"><code>chunkSize</code></em> lignes par
       structure <code class="structname">PGresult</code>, pas nécessairement juste
       une ligne. Cette fonction peut seulement être appelée immédiatement après
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> ou une de ses fonctions soeurs, avant
       toute autre opération sur la connexion, telle que
       <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> ou
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>.  Si elle est appelée au bon moment,
       la fonction active le mode par morceau pour la requête en cours et
       renvoie 1. Sinon le mode ne change pas et la fonction renvoie 0. Dans
       tous les cas, le mode revient à la normale après la fin de la requête
       en cours.
      </p></dd><dt id="LIBPQ-PQSETSINGLEROWMODE"><span class="term">
      <code class="function">PQsetSingleRowMode</code>
      <a id="id-1.7.3.13.7.1.2.1.2" class="indexterm"></a>
     </span> <a href="#LIBPQ-PQSETSINGLEROWMODE" class="id_link">#</a></dt><dd><p>
       Sélectionne le mode ligne simple pour la requête en cours d'exécution.

       </p><pre class="synopsis">
       int PQsetSingleRowMode(PGconn *conn);
       </pre><p>
      </p><p>
       Cette fonction peut seulement être appelée immédiatement après
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> ou une de ses fonctions sœurs, avant
       toute autre opération sur la connexion comme
       <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> ou
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>. Si elle est appelée au bon moment,
       la fonction active le mode ligne-à-ligne pour la requête en cours et
       renvoie 1. Sinon, le mode reste inchangé et la fonction renvoie 0. Dans
       tous les cas, le mode retourne à la normale après la fin de la requête
       en cours.
      </p></dd></dl></div><p>
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Lors du traitement d'une requête, le serveur peut renvoyer quelques
    lignes puis rencontrer une erreur, causant l'annulation de la requête.
    D'ordinaire, la bibliothèque partagée <span class="application">libpq</span>
    jette ces lignes et renvoie une erreur. Avec le mode ligne-à-ligne ou le
    mode par morceau,
    certaines lignes ont déjà pu être envoyées à l'application. Du coup, l'application
    verra quelques objets <code class="structname">PGresult</code> de statut
    <code class="literal">PGRES_SINGLE_TUPLE</code> or <code class="literal">PGRES_TUPLES_CHUNK</code> suivis par un objet de statut
    <code class="literal">PGRES_FATAL_ERROR</code>. Pour un bon comportement transactionnel,
    l'application doit être conçue pour invalider ou annuler tout ce qui a été
    fait avec les lignes précédemment traitées si la requête finit par échouer.
   </p></div></div>
