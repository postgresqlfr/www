---
title: "32.6. Récupérer le résultats des requêtes par morceau"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Récupérer le résultats des requêtes par morceau</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-single-row-mode.html">18</a> / <strong>17</strong> / <a href="../16/libpq-single-row-mode.html">16</a> / <a href="../15/libpq-single-row-mode.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.5. Mode pipeline</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-single-row-mode.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d&#x27;exécution">32.7. Annuler des requêtes en cours d&#x27;exécution <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.5. Mode pipeline</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-single-row-mode.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d&#x27;exécution">32.7. Annuler des requêtes en cours d&#x27;exécution <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-single-row-mode.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
