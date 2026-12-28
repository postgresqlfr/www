---
title: "38.7. Catégories de volatilité des fonctions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Catégories de volatilité des fonctions</span><div class="supported-versions">Supported Versions: <a href="../18/xfunc-volatility.html">18</a> / <a href="../17/xfunc-volatility.html">17</a> / <a href="../16/xfunc-volatility.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="xfunc-overload.html" title="38.6. Surcharge des fonctions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.6. Surcharge des fonctions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-volatility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures">38.8. Fonctions en langage de procédures <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.7\. Catégories de volatilité des fonctions { id="XFUNC-VOLATILITY" }

<div class="pgContent"><a id="id-1.8.3.10.2" class="indexterm"></a><a id="id-1.8.3.10.3" class="indexterm"></a><a id="id-1.8.3.10.4" class="indexterm"></a><a id="id-1.8.3.10.5" class="indexterm"></a><p>
     Chaque fonction a une classification de volatilité
     (<em class="firstterm">volatility</em>) comprenant
     <code class="literal">VOLATILE</code>, <code class="literal">STABLE</code> ou <code class="literal">IMMUTABLE</code>.
     <code class="literal">VOLATILE</code> est la valeur par défaut si la commande
     <a class="link" href="sql-createfunction.html" title="CREATE FUNCTION"><code class="command">CREATE FUNCTION</code></a> ne
     spécifie pas de catégorie. La catégorie de volatilité est une promesse
     à l'optimiseur sur le comportement de la fonction :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
        Une fonction <code class="literal">VOLATILE</code> peut tout faire, y compris modifier
        la base de données. Elle peut renvoyer différents
        résultats sur des appels successifs avec les mêmes arguments.
        L'optimiseur ne fait aucune supposition sur le comportement de telles
        fonctions. Une requête utilisant une fonction volatile réévaluera la
        fonction à chaque ligne où sa valeur est nécessaire.
       </p></li><li class="listitem"><p>
        Une fonction <code class="literal">STABLE</code> ne peut pas modifier la base de
        données et est garantie de renvoyer les mêmes résultats si elle est
        appelée avec les mêmes arguments pour toutes les lignes à l'intérieur
        d'une même instruction. Cette catégorie permet à l'optimiseur d'optimiser
        plusieurs appels de la fonction dans une seule requête. En particulier,
        vous pouvez utiliser en toute sécurité une expression contenant une
        telle fonction dans une condition de parcours d'index (car un parcours
        d'index évaluera la valeur de la comparaison une seule fois, pas une
        fois pour chaque ligne, utiliser une fonction <code class="literal">VOLATILE</code> dans
        une condition de parcours d'index n'est pas valide).
       </p></li><li class="listitem"><p>
        Une fonction <code class="literal">IMMUTABLE</code> ne peut pas modifier la base de
        données et est garantie de toujours renvoyer les mêmes résultats si
        elle est appelée avec les mêmes arguments. Cette catégorie permet à
        l'optimiseur de pré-évaluer la fonction quand une requête l'appelle
        avec des arguments constants. Par exemple, une requête comme
        <code class="literal">SELECT ... WHERE x = 2 + 2</code> peut être simplifiée pour
        obtenir <code class="literal">SELECT ... WHERE x = 4</code> car la fonction sous-jacente
        de l'opérateur d'addition est indiquée <code class="literal">IMMUTABLE</code>.
       </p></li></ul></div><p>

    </p><p>
     Pour une meilleure optimisation des résultats, vous devez mettre un label
     sur les fonctions avec la catégorie la plus volatile valide pour elles.
    </p><p>
     Toute fonction avec des effets de bord <span class="emphasis"><em>doit</em></span> être indiquée
     comme <code class="literal">VOLATILE</code>, de façon à ce que les appels ne puissent pas
     être optimisés. Même une fonction sans effets de bord doit être indiquée
     comme <code class="literal">VOLATILE</code> si sa valeur peut changer à l'intérieur
     d'une seule requête ; quelques exemples sont <code class="literal">random()</code>,
     <code class="literal">currval()</code>, <code class="literal">timeofday()</code>.
    </p><p>
     Un autre exemple important est que la famille de fonctions
     <code class="function">current_timestamp</code> est qualifiée comme
     <code class="literal">STABLE</code> car leurs valeurs ne changent pas à l'intérieur
     d'une transaction.
    </p><p>
     Il y a relativement peu de différences entre les catégories
     <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> en considérant les requêtes
     interactives qui sont planifiées et immédiatement exécutées : il
     importe peu que la fonction soit exécutée une fois lors de la
     planification ou une fois au lancement de l'exécution de la requête mais
     cela fait une grosse différence si le plan est sauvegardé et utilisé plus
     tard. Placer un label <code class="literal">IMMUTABLE</code> sur une fonction quand elle
     ne l'est pas vraiment pourrait avoir comme conséquence de la considérer
     prématurément comme une constante lors de la planification et résulterait en une valeur
     erronée lors d'une utilisation ultérieure de ce plan d'exécution.
     C'est un danger qui arrive lors de l'utilisation d'instructions préparées
     ou avec l'utilisation de langages de fonctions mettant les plans d'exécutions
     en cache (comme
     <span class="application">PL/pgSQL</span>).
    </p><p>
     Pour les fonctions écrites en SQL ou dans tout autre langage de procédure
     standard, la catégorie de volatibilité détermine une deuxième propriété
     importante, à savoir la visibilité de toute modification de données
     effectuées par la commande SQL qui a appelé la fonction. Une fonction
     <code class="literal">VOLATILE</code> verra les changements, une fonction
     <code class="literal">STABLE</code> ou <code class="literal">IMMUTABLE</code> ne les verra pas.
     Ce comportement est implémenté en utilisant le comportement par images de
     MVCC (voir <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a>) : les fonctions
     <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> utilisent une
     image établie au lancement de la requête appelante alors que les fonctions
     <code class="literal">VOLATILE</code> obtiennent une image fraiche au début de chaque
     requête qu'elles exécutent.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Les fonctions écrites en C peuvent gérer les images de la façon qu'elles
      le souhaitent, mais il est préférable de coder les fonctions C de la même
      façon.
     </p></div><p>
     À cause du comportement à base d'images, une fonction contenant seulement des commandes
     <code class="command">SELECT</code> peut être indiquée <code class="literal">STABLE</code> en toute sécurité
     même s'il sélectionne des données à partir de tables qui pourraient
     avoir subi des modifications entre temps par des requêtes concurrentes.
     <span class="productname">PostgreSQL</span> exécutera toutes les commandes d'une fonction
     <code class="literal">STABLE</code> en utilisant l'image établie par la requête appelante et
     n'aura qu'une vision figée de la base de données au cours de la requête.
    </p><p>
     Ce même comportement d'images est utilisé pour les commandes
     <code class="command">SELECT</code> à l'intérieur de fonctions <code class="literal">IMMUTABLE</code>. Il
     est généralement déconseillé de sélectionner des tables de la base de
     données à l'intérieur de fonctions <code class="literal">IMMUTABLE</code> car
     l'immutabilité sera rompue si le contenu de la table change. Néanmoins,
     <span class="productname">PostgreSQL</span> ne vous force pas à ne pas le faire.
    </p><p>
     Une erreur commune est de placer un label sur une fonction
     <code class="literal">IMMUTABLE</code> quand son résultat dépend d'un paramètre de
     configuration. Par exemple, une fonction qui manipule des types date/heure
     pourrait bien avoir des résultats dépendant du paramètre
     <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a>. Pour être sécurisées, de telles
     fonctions devraient avoir le label <code class="literal">STABLE</code> à la place.
    </p><div class="note"><h3 class="title">Note</h3><p>
      <span class="productname">PostgreSQL</span> requiert que les fonctions
      <code class="literal">STABLE</code> et <code class="literal">IMMUTABLE</code> ne contiennent
      aucune commande SQL autre que <code class="command">SELECT</code> pour éviter les
      modifications de données (ceci n'a pas été complètement testé car de
      telles fonctions pourraient toujours appeler des fonctions
      <code class="literal">VOLATILE</code> qui modifient la base de données. Si vous le
      faites, vous trouverez que la fonction <code class="literal">STABLE</code> ou
      <code class="literal">IMMUTABLE</code> n'est pas au courant des modifications
      effectuées sur la base de données par la fonction appelée, car elles
      sont cachées depuis son image).
     </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xfunc-overload.html" title="38.6. Surcharge des fonctions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.6. Surcharge des fonctions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-volatility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc-pl.html" title="38.8. Fonctions en langage de procédures">38.8. Fonctions en langage de procédures <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/xfunc-volatility.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xfunc.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
