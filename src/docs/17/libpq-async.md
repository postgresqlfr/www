---
title: "32.4. Traitement des commandes asynchrones"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Traitement des commandes asynchrones</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-async.html">18</a> / <strong>17</strong> / <a href="../16/libpq-async.html">16</a> / <a href="../15/libpq-async.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-exec.html" title="32.3. Fonctions d&#x27;exécution de commandes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.3. Fonctions d&#x27;exécution de commandes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-async.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline">32.5. Mode pipeline <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.4\. Traitement des commandes asynchrones { id="LIBPQ-ASYNC" }

<div class="pgContent"><a id="id-1.7.3.11.2" class="indexterm"></a><p>
   La fonction <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> est adéquate pour soumettre des
   commandes aux applications standards, synchrones. Néanmoins, elle a quelques
   défauts pouvant être d'importance à certains utilisateurs :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> attend que la commande se termine. L'application
      pourrait avoir du travail ailleurs (comme le rafraîchissement de
      l'interface utilisateur), auquel cas elle ne voudra pas être bloquée en attente
      de la réponse.
     </p></li><li class="listitem"><p>
      Comme l'exécution de l'application cliente est suspendue en attendant le
      résultat, il est difficile pour l'application de décider qu'elle voudrait
      annuler la commande en cours (c'est possible avec un gestionnaire de signaux
      mais pas autrement).
     </p></li><li class="listitem"><p>
      <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> ne peut renvoyer qu'une structure
      <code class="structname">PGresult</code>. Si la chaîne de commande soumise contient
      plusieurs commandes <acronym class="acronym">SQL</acronym>, toutes les structures
      <code class="structname">PGresult</code> sont annulées par
      <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a>, sauf la dernière.
     </p></li><li class="listitem"><p>
      <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> récupère toujours le résultat entier de la
      commande, le mettant en cache dans une seule structure
      <code class="structname">PGresult</code>. Bien que cela simplifie la logique
      de la gestion des erreurs pour l'application, cela peut ne pas se
      révéler pratique pour les résultats contenant de nombreuses lignes.
     </p></li></ul></div><p>
  </p><p>
   Les applications qui n'apprécient pas ces limitations peuvent utiliser à la
   place les fonctions sous-jacentes à partir desquelles <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> est construit : <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> et <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>. Il
   existe aussi
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERYPARAMS"><code class="function">PQsendQueryParams</code></a>,
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDPREPARE"><code class="function">PQsendPrepare</code></a>,
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERYPREPARED"><code class="function">PQsendQueryPrepared</code></a>,
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDDESCRIBEPREPARED"><code class="function">PQsendDescribePrepared</code></a>,
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDDESCRIBEPORTAL"><code class="function">PQsendDescribePortal</code></a>,
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDCLOSEPREPARED"><code class="function">PQsendClosePrepared</code></a> et
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDCLOSEPORTAL"><code class="function">PQsendClosePortal</code></a>,
   pouvant être utilisées avec <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour
   dupliquer les fonctionnalités de, respectivement,
   <a class="xref" href="libpq-exec.html#LIBPQ-PQEXECPARAMS"><code class="function">PQexecParams</code></a>,
   <a class="xref" href="libpq-exec.html#LIBPQ-PQPREPARE"><code class="function">PQprepare</code>
       </a>,
   <a class="xref" href="libpq-exec.html#LIBPQ-PQEXECPREPARED"><code class="function">PQexecPrepared</code></a>,
   <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPREPARED"><code class="function">PQdescribePrepared</code></a>,
   <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPORTAL"><code class="function">PQdescribePortal</code></a>
   <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPREPARED"><code class="function">PQclosePrepared</code></a> et
   <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPORTAL"><code class="function">PQclosePortal</code></a>

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSENDQUERY"><span class="term"><code class="function">PQsendQuery</code><a id="id-1.7.3.11.4.19.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDQUERY" class="id_link">#</a></dt><dd><p>
       Soumet une commande au serveur sans attendre le(s) résultat(s). 1 est
       renvoyé si la commande a été correctement envoyée et 0 dans le cas
       contraire (auquel cas, utilisez la fonction <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a>
       pour obtenir plus d'informations sur l'échec).
       </p><pre class="synopsis">int PQsendQuery(PGconn *conn, const char *command);</pre><p>

       Après un appel réussi à <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a>, appelez
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> une ou plusieurs fois pour obtenir
       les résultats. <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> ne peut pas être appelé
       de nouveau (sur la même connexion) tant que
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> ne renvoie pas de pointeur NULL,
       indiquant que la commande a terminé.
      </p><p>
       Dans le mode pipeline, Cette fonction est interdite.
      </p></dd><dt id="LIBPQ-PQSENDQUERYPARAMS"><span class="term"><code class="function">PQsendQueryParams</code><a id="id-1.7.3.11.4.19.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDQUERYPARAMS" class="id_link">#</a></dt><dd><p>
       Soumet une commande et des paramètres séparés au serveur sans
       attendre le(s) résultat(s).
       </p><pre class="synopsis">int PQsendQueryParams(PGconn *conn,
                             const char *command,
                             int nParams,
                             const Oid *paramTypes,
                             const char * const *paramValues,
                             const int *paramLengths,
                             const int *paramFormats,
                             int resultFormat);
       </pre><p>

       Ceci est équivalent à <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> sauf que les
       paramètres de requêtes peuvent être spécifiés séparément à partir de la chaîne de
       requête. Les paramètres de la fonction sont gérés de façon identique à
       <a class="xref" href="libpq-exec.html#LIBPQ-PQEXECPARAMS"><code class="function">PQexecParams</code></a>.
      </p></dd><dt id="LIBPQ-PQSENDPREPARE"><span class="term"><code class="function">PQsendPrepare</code><a id="id-1.7.3.11.4.19.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDPREPARE" class="id_link">#</a></dt><dd><p>
       Envoie une requête pour créer une instruction préparée avec les paramètres
       donnés et redonne la main sans attendre la fin de son exécution.
       </p><pre class="synopsis">      int PQsendPrepare(PGconn *conn,
         const char *stmtName,
         const char *query,
         int nParams,
         const Oid *paramTypes);
       </pre><p>

       Ceci est la version asynchrone de <a class="xref" href="libpq-exec.html#LIBPQ-PQPREPARE"><code class="function">PQprepare</code>
       </a> : elle
       renvoie 1 si elle a été capable d'envoyer la requête, 0 sinon. Après un
       appel terminé avec succès, appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour
       déterminer si le serveur a créé avec succès l'instruction préparée. Les
       paramètres de la fonction sont gérés de façon identique à
       <a class="xref" href="libpq-exec.html#LIBPQ-PQPREPARE"><code class="function">PQprepare</code>
       </a>.
      </p></dd><dt id="LIBPQ-PQSENDQUERYPREPARED"><span class="term"><code class="function">PQsendQueryPrepared</code><a id="id-1.7.3.11.4.19.4.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDQUERYPREPARED" class="id_link">#</a></dt><dd><p>
       Envoie une requête pour exécuter une instruction préparée avec des
       paramètres donnés sans attendre le(s) résultat(s).
       </p><pre class="synopsis">int PQsendQueryPrepared(PGconn *conn,
                               const char *stmtName,
                               int nParams,
                               const char * const *paramValues,
                               const int *paramLengths,
                               const int *paramFormats,
                               int resultFormat);
       </pre><p>

       Ceci est similaire à <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERYPARAMS"><code class="function">PQsendQueryParams</code></a> mais la
       commande à exécuter est spécifiée en nommant une instruction
       préparée précédente au lieu de donner une chaîne contenant la
       requête. Les paramètres de la fonction sont gérés de façon identique à
       <a class="xref" href="libpq-exec.html#LIBPQ-PQEXECPREPARED"><code class="function">PQexecPrepared</code></a>.
      </p></dd><dt id="LIBPQ-PQSENDDESCRIBEPREPARED"><span class="term"><code class="function">PQsendDescribePrepared</code><a id="id-1.7.3.11.4.19.5.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDDESCRIBEPREPARED" class="id_link">#</a></dt><dd><p>
       Soumet une requête pour obtenir des informations sur l'instruction
       préparée indiquée sans attendre sa fin.
       </p><pre class="synopsis">
        int PQsendDescribePrepared(PGconn *conn, const char *stmtName);
       </pre><p>

       Ceci est la version asynchrone de <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPREPARED"><code class="function">PQdescribePrepared</code></a> :
       elle renvoie 1 si elle a été capable d'envoyer la requête, 0 dans le cas
       contraire. Après un appel réussi, appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
       pour obtenir les résultats.
       Les paramètres de la fonction sont gérés de façon identique à
       <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPREPARED"><code class="function">PQdescribePrepared</code></a>.
      </p></dd><dt id="LIBPQ-PQSENDDESCRIBEPORTAL"><span class="term"><code class="function">PQsendDescribePortal</code><a id="id-1.7.3.11.4.19.6.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDDESCRIBEPORTAL" class="id_link">#</a></dt><dd><p>
       Soumet une requête pour obtenir des informations sur le portail indiqué
       sans attendre la fin de la commande.
       </p><pre class="synopsis">
        int PQsendDescribePortal(PGconn *conn, const char *portalName);
       </pre><p>

       Ceci est la version asynchrone de <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPORTAL"><code class="function">PQdescribePortal</code></a> :
       elle renvoie 1 si elle a été capable d'envoyer la requête, 0 dans le cas
       contraire. Après un appel réussi, appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
       pour obtenir les résultats.
       Les paramètres de la fonction sont gérés de façon identique à
       <a class="xref" href="libpq-exec.html#LIBPQ-PQDESCRIBEPORTAL"><code class="function">PQdescribePortal</code></a>.
      </p></dd><dt id="LIBPQ-PQSENDCLOSEPREPARED"><span class="term"><code class="function">PQsendClosePrepared</code><a id="id-1.7.3.11.4.19.7.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDCLOSEPREPARED" class="id_link">#</a></dt><dd><p>
       Soumet une demande pour fermer la requête préparée indiquée, sans
       attendre la fin de la demande.
</p><pre class="synopsis">
int PQsendClosePrepared(PGconn *conn, const char *stmtName);
</pre><p>

       Ceci est la version asynchrone de <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPREPARED"><code class="function">PQclosePrepared</code></a> : elle renvoie 1 si elle a été
       capable d'envoyer la demande, et 0 dans le cas contraire. Après un appel
       réussi, appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour obtenir le
       résultat. Les paramètres de la fonction sont gérées de la même façon que
       pour <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPREPARED"><code class="function">PQclosePrepared</code></a>.
      </p></dd><dt id="LIBPQ-PQSENDCLOSEPORTAL"><span class="term"><code class="function">PQsendClosePortal</code><a id="id-1.7.3.11.4.19.8.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSENDCLOSEPORTAL" class="id_link">#</a></dt><dd><p>
       Soumet une demande pour fermer le portail indiqué, sans attendre la fin
       de la demande.
</p><pre class="synopsis">
int PQsendClosePortal(PGconn *conn, const char *portalName);
</pre><p>

       Ceci est la version asynchrone de <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPORTAL"><code class="function">PQclosePortal</code></a> : elle renvoie 1 si elle a été
       capable d'envoyer la demande, et 0 dans le cas contraire. Après un appel
       réussi, appelez <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> pour obtenir le
       résultat. Les paramètres de la fonction sont gérées de la même façon que
       pour <a class="xref" href="libpq-exec.html#LIBPQ-PQCLOSEPORTAL"><code class="function">PQclosePortal</code></a>.
      </p></dd><dt id="LIBPQ-PQGETRESULT"><span class="term"><code class="function">PQgetResult</code><a id="id-1.7.3.11.4.19.9.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQGETRESULT" class="id_link">#</a></dt><dd><p>
       Attend le prochain résultat d'un appel précédent à
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERYPARAMS"><code class="function">PQsendQueryParams</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDPREPARE"><code class="function">PQsendPrepare</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERYPREPARED"><code class="function">PQsendQueryPrepared</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDDESCRIBEPREPARED"><code class="function">PQsendDescribePrepared</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDDESCRIBEPORTAL"><code class="function">PQsendDescribePortal</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDDESCRIBEPORTAL"><code class="function">PQsendDescribePortal</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDCLOSEPREPARED"><code class="function">PQsendClosePrepared</code></a>,
       <a class="xref" href="libpq-async.html#LIBPQ-PQSENDCLOSEPORTAL"><code class="function">PQsendClosePortal</code></a>,
       <a class="xref" href="libpq-pipeline-mode.html#LIBPQ-PQSENDPIPELINESYNC"><code class="function">PQsendPipelineSync</code></a> ou
       <a class="xref" href="libpq-pipeline-mode.html#LIBPQ-PQPIPELINESYNC"><code class="function">PQpipelineSync</code></a>, et le renvoie. Un pointeur
       NULL est renvoyé quand la commande est terminée et qu'il n'y aura plus
       de résultats.
       </p><pre class="synopsis">PGresult *PQgetResult(PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> doit être appelé de façon répétée
       jusqu'à ce qu'il retourne un pointeur NULL indiquant que la commande
       s'est terminée. (Si appelée à un moment où aucune commande n'est
       active, <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> renverra juste immédiatement un
       pointeur NULL). Chaque résultat non NULL provenant de
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> devrait être traité en utilisant les
       mêmes fonctions d'accès à <code class="structname">PGresult</code> que celles
       précédemment décrites. N'oubliez pas de libérer chaque objet résultat
       avec <a class="xref" href="libpq-exec.html#LIBPQ-PQCLEAR"><code class="function">PQclear</code></a> quand vous en avez terminé.
       Notez que <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> bloquera seulement si la
       commande est active et que les données nécessaires en réponse n'ont
       pas encore été lues par <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a>.
      </p><p>
       Dans le mode pipeline, <code class="function">PQgetResult</code> retournera
       normalement jusqu'à l'arrivée d'une erreur ; pour les requêtes
       suivantes envoyées après celle qui a causé l'erreur jusqu'au point
       suivant de synchronisation (ce dernier exclus), un résultat spécial de
       type <code class="literal">PGRES_PIPELINE_ABORTED</code> sera renvoyé, et un
       pointeur nul sera renvoyé après cela. Quand le pointde synchronisation
       du pipeline est atteint, un résultat de type
       <code class="literal">PGRES_PIPELINE_SYNC</code> sera renvoyé. Le résultat de la
       requête suivant le point de synchronisation suit immédiatement
       (autrement dit aucun pointeur nul n'est renvoyé après le point de
       synchronisation).
      </p><div class="note"><h3 class="title">Note</h3><p>
        Même quand <a class="xref" href="libpq-exec.html#LIBPQ-PQRESULTSTATUS"><code class="function">PQresultStatus</code></a> indique une erreur
        fatale, <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> doit être appelé
        jusqu'à ce qu'il renvoie un pointeur NULL pour permettre à
        <span class="application">libpq</span> de traiter l'information sur
        l'erreur correctement.
       </p></div></dd></dl></div><p>
  </p><p>
   Utiliser <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> et <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
   résout un des problèmes de <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> : si une chaîne de
   commande contient plusieurs commandes <acronym class="acronym">SQL</acronym>, les résultats de
   ces commandes peuvent être obtenus individuellement (ceci permet une simple
   forme de traitement en parallèle : le client peut gérer les résultats
   d'une commande alors que le serveur travaille sur d'autres requêtes de la même
   chaîne de commandes).
  </p><p>
   Une autre fonctionnalité fréquemment demandée, pouvant être obtenue avec
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a> et <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
   est la récupération d'un gros résultat avec un nombre limité de lignes à
   la fois. Ceci est discuté dans <a class="xref" href="libpq-single-row-mode.html" title="32.6. Récupérer le résultats des requêtes par morceau">Section 32.6</a>.
  </p><p>
   Néanmoins, appeler <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>
   causera toujours un blocage du client jusqu'à la fin de la prochaine commande
   <acronym class="acronym">SQL</acronym>. Ceci est évitable en utilisant proprement deux
   fonctions supplémentaires :

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQCONSUMEINPUT"><span class="term"><code class="function">PQconsumeInput</code><a id="id-1.7.3.11.7.3.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQCONSUMEINPUT" class="id_link">#</a></dt><dd><p>
       Si l'entrée est disponible à partir du serveur, la consomme.
       </p><pre class="synopsis">int PQconsumeInput(PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> renvoie normalement 1 indiquant
       <span class="quote">« <span class="quote">aucune erreur</span> »</span>, mais renvoie zéro s'il y a eu une erreur (auquel
       cas <a class="xref" href="libpq-status.html#LIBPQ-PQERRORMESSAGE">
      <code class="function">PQerrorMessage</code>
      
     </a> peut être consulté). Notez que le
       résultat ne dit pas si des données ont été récupérées en entrée. Après avoir
       appelé <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a>, l'application devrait vérifier
       <a class="xref" href="libpq-async.html#LIBPQ-PQISBUSY"><code class="function">PQisBusy</code></a> et/ou <code class="function">PQnotifies</code> pour voir
       si leur état a changé.
      </p><p>
       <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> peut être appelée même si l'application
       n'est pas encore préparée à traiter un résultat ou une notification. La fonction
       lira les données disponibles et les sauvegardera dans un tampon indiquant
       ainsi qu'une lecture d'un <code class="function">select()</code> est possible.
       L'application peut donc utiliser <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> pour
       effacer la condition <code class="function">select()</code> immédiatement, puis
       examiner les résultats à loisir.
      </p></dd><dt id="LIBPQ-PQISBUSY"><span class="term"><code class="function">PQisBusy</code><a id="id-1.7.3.11.7.3.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQISBUSY" class="id_link">#</a></dt><dd><p>
       Renvoie 1 si une commande est occupée, c'est-à-dire que
       <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> bloque en attendant une entrée. Un zéro
       indique que <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> peut être appelé avec
       l'assurance de ne pas bloquer.
       </p><pre class="synopsis">int PQisBusy(PGconn *conn);
       </pre><p>
      </p><p>
       <a class="xref" href="libpq-async.html#LIBPQ-PQISBUSY"><code class="function">PQisBusy</code></a> ne tentera pas lui-même de lire les données à
       partir du serveur ; du coup, <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> doit être
       appelé d'abord ou l'état occupé ne prendra jamais fin.
      </p></dd></dl></div><p>
  </p><p>
   Une application typique de l'utilisation de ces fonctions aura une boucle
   principale utilisant <code class="function">select()</code> ou <code class="function">poll()</code> pour
   attendre que toutes les conditions soient remplies. Une des conditions
   sera la disponibilité des données à partir du serveur, ce qui signifie des données
   lisibles pour <code class="function">select()</code> sur le descripteur de
   fichier identifié par <a class="xref" href="libpq-status.html#LIBPQ-PQSOCKET"><code class="function">PQsocket</code></a>. Lorsque la boucle
   principale détecte la disponibilité de données, elle devrait appeler
   <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> pour lire l'en-tête. Elle peut ensuite appeler
   <a class="xref" href="libpq-async.html#LIBPQ-PQISBUSY"><code class="function">PQisBusy</code></a> suivi par <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> si
   <a class="xref" href="libpq-async.html#LIBPQ-PQISBUSY"><code class="function">PQisBusy</code></a> renvoie false (0). Elle peut aussi appeler
   <code class="function">PQnotifies</code> pour détecter les messages <code class="command">NOTIFY</code>
   (voir la <a class="xref" href="libpq-notify.html" title="32.9. Notification asynchrone">Section 32.9</a>).
  </p><p>
   Un client qui utilise
   <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a>/<a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a> peut aussi
   tenter d'annuler une commande en cours de traitement par le
   serveur ; voir la <a class="xref" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d'exécution">Section 32.7</a>. Mais quelle que soit la valeur
   renvoyée par <a class="xref" href="libpq-cancel.html#LIBPQ-PQCANCELBLOCKING"><code class="function">PQcancelBlocking</code></a>, l'application doit continuer avec
   la séquence normale de lecture du résultat en utilisant
   <a class="xref" href="libpq-async.html#LIBPQ-PQGETRESULT"><code class="function">PQgetResult</code></a>. Une annulation réussie causera simplement une
   fin plus rapide de la commande.
  </p><p>
   En utilisant les fonctions décrites ci-dessus, il est possible d'éviter le
   blocage pendant l'attente de données du serveur. Néanmoins, il est toujours
   possible que l'application se bloque en attendant l'envoi vers le serveur.
   C'est relativement peu fréquent mais cela peut arriver si de très longues
   commandes SQL ou données sont envoyées (mais c'est bien plus probable si
   l'application envoie des données via <code class="command">COPY IN</code>). Pour
   éviter cette possibilité et parvenir à des opérations de bases de données
   totalement non bloquantes, les fonctions supplémentaires suivantes peuvent
   être utilisées.

   </p><div class="variablelist"><dl class="variablelist"><dt id="LIBPQ-PQSETNONBLOCKING"><span class="term"><code class="function">PQsetnonblocking</code><a id="id-1.7.3.11.10.2.1.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQSETNONBLOCKING" class="id_link">#</a></dt><dd><p>
       Initialise le statut non bloquant de la connexion.
       </p><pre class="synopsis">int PQsetnonblocking(PGconn *conn, int arg);
       </pre><p>
      </p><p>
       Initialise l'état de la connexion à non bloquant si
       <em class="parameter"><code>arg</code></em> vaut 1 et à bloquant si
       <em class="parameter"><code>arg</code></em> vaut 0. Renvoie 0 si OK, -1 en cas d'erreur.
      </p><p>
       Dans l'état non bloquant, les appels réussis à <a class="xref" href="libpq-async.html#LIBPQ-PQSENDQUERY"><code class="function">PQsendQuery</code></a>, <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTLINE"><code class="function">PQputline</code></a>, <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTNBYTES"><code class="function">PQputnbytes</code></a>, <a class="xref" href="libpq-copy.html#LIBPQ-PQPUTCOPYDATA"><code class="function">PQputCopyData</code></a> et
       <a class="xref" href="libpq-copy.html#LIBPQ-PQENDCOPY"><code class="function">PQendcopy</code></a> ne bloqueront pas ; leurs
       modifications seront stockées dans un tampon local de sortie jusqu'à ce
       qu'elles soient vidées sur disque. Les appels échoués renverront une
       erreur et devront être tentés de nouveau.
      </p><p>
       Notez que <a class="xref" href="libpq-exec.html#LIBPQ-PQEXEC"><code class="function">PQexec</code></a> n'honore pas le mode non
       bloquant ; s'il est appelé, il agira d'une façon bloquante malgré tout.
      </p></dd><dt id="LIBPQ-PQISNONBLOCKING"><span class="term"><code class="function">PQisnonblocking</code><a id="id-1.7.3.11.10.2.2.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQISNONBLOCKING" class="id_link">#</a></dt><dd><p>
       Renvoie le statut bloquant de la connexion à la base de données.
       </p><pre class="synopsis">int PQisnonblocking(const PGconn *conn);
       </pre><p>
      </p><p>
       Renvoie 1 si la connexion est en mode non bloquant, 1 dans le
       cas contraire.
      </p></dd><dt id="LIBPQ-PQFLUSH"><span class="term"><code class="function">PQflush</code><a id="id-1.7.3.11.10.2.3.1.2" class="indexterm"></a></span> <a href="#LIBPQ-PQFLUSH" class="id_link">#</a></dt><dd><p>
       Tente de vider les données des queues de sortie du serveur. Renvoie 0 en cas de
       succès (ou si la queue d'envoi est vide), -1 en cas d'échec quelle que soit la
       raison ou 1 s'il a été incapable d'envoyer encore toutes les données dans la
       queue d'envoi (ce cas arrive seulement si la connexion est non bloquante).
       </p><pre class="synopsis">int PQflush(PGconn *conn);
       </pre><p>
      </p></dd></dl></div><p>
  </p><p>
   Après avoir envoyé une commande ou des données dans une connexion non bloquante,
   appelez <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a>. S'il renvoie 1, attendez que la socket
   devienne prête en lecture ou en écriture. Si elle est prête en écriture,
   appelez de nouveau <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a>. Si elle est prête en lecture,
   appelez <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a>, puis appelez
   <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a>. Répétez jusqu'à ce que
   <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a> renvoie 0. (Il est nécessaire de vérifier si elle
   est prête en lecture, et de vidanger l'entrée avec
   <a class="xref" href="libpq-async.html#LIBPQ-PQCONSUMEINPUT"><code class="function">PQconsumeInput</code></a> car le serveur peut bloquer en essayant
   d'envoyer des données, par exemple des messages NOTICE, et ne va pas lire nos
   données tant que nous n'avons pas lu les siennes.) Une fois que
   <a class="xref" href="libpq-async.html#LIBPQ-PQFLUSH"><code class="function">PQflush</code></a> renvoie 0, attendez que la socket soit disponible
   en lecture, puis lisez la réponse comme décrit ci-dessus.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-exec.html" title="32.3. Fonctions d&#x27;exécution de commandes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.3. Fonctions d&#x27;exécution de commandes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-async.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-pipeline-mode.html" title="32.5. Mode pipeline">32.5. Mode pipeline <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-async.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
