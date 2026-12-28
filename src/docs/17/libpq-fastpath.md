---
title: "32.8. Interface rapide (Fast Path)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Interface rapide (Fast Path)</span><div class="supported-versions">Supported Versions: <a href="../18/libpq-fastpath.html">18</a> / <strong>17</strong> / <a href="../16/libpq-fastpath.html">16</a> / <a href="../15/libpq-fastpath.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d&#x27;exécution"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.7. Annuler des requêtes en cours d&#x27;exécution</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-fastpath.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-notify.html" title="32.9. Notification asynchrone">32.9. Notification asynchrone <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.8\. Interface rapide (Fast Path) { id="LIBPQ-FASTPATH" }

<div class="pgContent"><a id="id-1.7.3.15.2" class="indexterm"></a><a id="id-1.7.3.15.3" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> fournit une interface rapide
   (<span class="foreignphrase"><em class="foreignphrase">Fast Path</em></span>) pour des appels de fonctions
   simples au serveur.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Cette interface n'est pas sûr et ne devrait pas être utilisée. Quand
    <em class="parameter"><code>result_is_int</code></em> est configuré à <code class="literal">0</code>,
    <code class="function">PQfn</code> pourrait écrire des données au delà de la fin de
    <em class="parameter"><code>result_buf</code></em>, que le buffer est suffisamment de place
    ou pas pour le nombre d'octets demandé. De plus, elle est obsolète
    car vous pourriez réaliser les mêmes
    choses avec des performances similaires et plus de fonctionnalités en initialisant
    une instruction préparée pour définir l'appel de fonction. Puis, exécuter
    l'instruction avec une transmission binaire des paramètres et des substitutions
    de résultats pour un appel de fonction à chemin rapide.
   </p></div><p>
   La fonction <code class="function" id="LIBPQ-PQFN">PQfn</code><a id="id-1.7.3.15.6.2" class="indexterm"></a> demande
   l'exécution d'une fonction du serveur via l'interface de chemin rapide :
   </p><pre class="synopsis">PGresult* PQfn(PGconn* conn,
                   int fnid,
                   int *result_buf,
                   int *result_len,
                   int result_is_int,
                   const PQArgBlock *args,
                   int nargs);

    typedef struct
    {
        int len;
        int isint;
        union
        {
            int *ptr;
            int integer;
        } u;
    } PQArgBlock;
   </pre><p>
  </p><p>
   L'argument <em class="parameter"><code>fnid</code></em> est l'OID de la fonction à exécuter.
   <em class="parameter"><code>args</code></em> et <em class="parameter"><code>nargs</code></em> définissent les
   paramètres à passer à la fonction ; ils doivent correspondre à la liste
   d'arguments déclarés de la fonction. Quand le champ
   <em class="parameter"><code>isint</code></em> d'une structure est vrai, la valeur de
   <em class="parameter"><code>u.integer</code></em> est envoyée au serveur en tant qu'entier de
   la longueur indiquée (qui doit être 2 ou 4 octets) ; les permutations
   d'octets adéquates sont opérées.
   Quand <em class="parameter"><code>isint</code></em> est faux, le nombre
   d'octets indiqué sur <em class="parameter"><code>*u.ptr</code></em> est envoyé sans
   traitement ; les données doivent être dans le format attendu par le
   serveur pour la transmission binaire du type de données de l'argument de la
   fonction. (La déclaration de <em class="parameter"><code>u.ptr</code></em> en tant que type
   <code class="type">int *</code> est historique ; il serait préférable de la considérer
   comme un <code class="type">void *</code>.) <em class="parameter"><code>result_buf</code></em> pointe vers
   le tampon dans lequel placer le code de retour de la fonction. L'appelant doit
   avoir alloué suffisamment d'espace pour stocker le code de retour (il n'y a
   pas de vérification !). La longueur effective du résultat en octet sera
   renvoyée dans l'entier pointé par <em class="parameter"><code>result_len</code></em>. Si un
   résultat sur un entier de 2 ou 4 octets est attendu, initialisez
   <em class="parameter"><code>result_is_int</code></em> à 1, sinon initialisez-le à 0.
   Initialiser <em class="parameter"><code>result_is_int</code></em> à 1 fait que
   <span class="application">libpq</span> permute les octets de la valeur si nécessaire,
   de façon à ce que la bonne valeur <code class="type">int</code> soit délivrée pour la
   machine cliente ; notez qu'un entier sur quatre octets est fourni dans
   <em class="parameter"><code>*result_buf</code></em> pour chaque taille de résultat autorisée. Quand
   <em class="parameter"><code>result_is_int</code></em> vaut 0, la chaîne d'octets au format
   binaire envoyée par le serveur est renvoyée non modifiée. (Dans ce cas, il est
   préférable de considérer <em class="parameter"><code>result_buf</code></em> comme étant du type
   <code class="type">void *</code>.)
  </p><p>
   <code class="function">PQfn</code> renvoie toujours un pointeur
   <code class="structname">PGresult</code> valide, avec un statut
   <code class="literal">PGRES_COMMAND_OK</code> en cas de succès et
   <code class="literal">PGRES_FATAL_ERROR</code> si un problème a été rencontré. L'état
   du résultat devrait être vérifié avant que le résultat ne soit utilisé. Le
   demandeur est responsable de la libération de la structure
   <code class="structname">PGresult</code> avec <code class="function">PQclear</code> lorsque
   celle-ci n'est plus nécessaire.
  </p><p>
   Pour passer un argument NULL à la fonction, configurez le champ
   <em class="parameter"><code>len</code></em> de cette structure à
   <code class="literal">-1</code> ; les champs <em class="parameter"><code>isint</code></em>
   et <em class="parameter"><code>u</code></em> sont alors hors sujet.
  </p><p>
   Si la fonction renvoie NULL, <em class="parameter"><code>*result_len</code></em> est
   configuré à <code class="literal">-1</code>, et <em class="parameter"><code>*result_buf</code></em>
   n'est pas modifié.
  </p><p>
   Notez qu'il n'est pas possible de gérer des ensembles de résultats en
   utilisant cette interface. De plus, la fonction doit être une fonction
   standard, par une fonction d'agrégat ou une fonction de fenêtrage.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="libpq-cancel.html" title="32.7. Annuler des requêtes en cours d&#x27;exécution"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.7. Annuler des requêtes en cours d&#x27;exécution</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="libpq.html" title="Chapitre 32. libpq  --  Bibliothèque C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/libpq-fastpath.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="libpq-notify.html" title="32.9. Notification asynchrone">32.9. Notification asynchrone <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/libpq-fastpath.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/libpq.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
