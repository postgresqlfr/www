<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>34.8. Interface rapide (Fast Path)</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="libpq-cancel.html" title="34.7. Annuler des requêtes en cours d'exécution" /><link rel="next" href="libpq-notify.html" title="34.9. Notification asynchrone" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="libpq.html"><span class="application">libpq</span>  --  Bibliothèque C</a></span> » <span class="breadcrumb-node">Interface rapide (Fast Path)</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-cancel.html" title="34.7. Annuler des requêtes en cours d'exécution">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="libpq.html" title="Chapitre 34. libpq  --  Bibliothèque C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="libpq-notify.html" title="34.9. Notification asynchrone">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.7. Annuler des requêtes en cours d'exécution </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.9. Notification asynchrone</td></tr></table></div><div class="sect1" id="LIBPQ-FASTPATH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">34.8. Interface rapide (Fast Path) <a href="#LIBPQ-FASTPATH" class="id_link">#</a></h2></div></div></div><a id="id-1.7.3.15.2" class="indexterm"></a><a id="id-1.7.3.15.3" class="indexterm"></a><p>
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
  </p></div></div></body></html>