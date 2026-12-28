---
title: "54.3. Guide de style des messages d'erreur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Guide de style des messages d'erreur</span><div class="supported-versions">Supported Versions: <a href="../18/error-style-guide.html">18</a> / <strong>17</strong> / <a href="../16/error-style-guide.html">16</a> / <a href="../15/error-style-guide.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="error-message-reporting.html" title="54.2. Reporter les erreurs dans le serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.2. Reporter les erreurs dans le serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/error-style-guide.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="source-conventions.html" title="54.4. Conventions diverses de codage">54.4. Conventions diverses de codage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.3\. Guide de style des messages d'erreur { id="ERROR-STYLE-GUIDE" }

<div class="pgContent"><p>
    Ce guide de style est fourni dans l'espoir de maintenir une
    cohérence et un style facile à comprendre dans tous les messages
    générés par <span class="productname">PostgreSQL</span>.
   </p></div>

### Ce qui va où { id="ERROR-STYLE-GUIDE-WHAT-GOES-WHERE" }

<div class="pgContent"><p>
    Le message primaire devrait être court, factuel et éviter les
    références aux détails d'exécution comme le nom de fonction
    spécifique. <span class="quote">« <span class="quote">Court</span> »</span> veut dire <span class="quote">« <span class="quote">devrait tenir
    sur une ligne dans des conditions normales</span> »</span>.  Utilisez un
    message détail si nécessaire pour garder le message primaire court
    ou si vous sentez le besoin de mentionner les détails de
    l'implémentation comme un appel système particulier qui échoue.
    Les messages primaires et détails doivent être factuels.  Utilisez
    un message conseil pour les suggestions à propos de quoi faire
    pour fixer le problème, spécialement si la suggestion ne pourrait
    pas toujours être applicable.
   </p><p>
    Par exemple, au lieu de :
</p><pre class="programlisting">IpcMemoryCreate: shmget(clé=%d, taille=%u, 0%o) a échoué : %m
(plus un long supplément qui est basiquement un conseil)</pre><p>
écrivez :
</p><pre class="programlisting">Primary:    Ne peut pas créer un segment en mémoire partagée : %m
Detail:      L'appel système qui a échoué était shmget(key=%d, size=%u, 0%o).
Hint:     Le supplément, écrit sous la forme d'une phrase complète.</pre><p>
   </p><p>
    Raisonnement : garder le message primaire court aide à le garder
    au point et laisse les clients présenter un espace à l'écran sur
    la supposition qu'une ligne est suffisante pour les messages
    d'erreurs. Les messages détails et conseils peuvent être relégués
    à un mode verbeux ou peut-être dans une fenêtre pop-up détaillant
    l'erreur. De plus, les détails et les conseils devront
    normalement être supprimés des traces du serveur pour gagner de
    l'espace.  La référence aux détails d'implémentation est à éviter
    puisque les utilisateurs ne sont pas supposés connaître tous les
    détails.
   </p></div>

### Formatage { id="ERROR-STYLE-GUIDE-FORMATTING" }

<div class="pgContent"><p>
    N'émettez pas d'hypothèses spécifiques à propos du formatage dans
    les messages textes.  Attendez-vous à ce que les clients et les traces
    du serveur enveloppent les lignes pour correspondre à leurs
    propres besoins.  Dans les longs messages, les caractères
    d'interlignes (\n) peuvent être utilisés pour indiquer les
    coupures suggérées d'un paragraphe.  Ne terminez pas un message
    avec un caractère d'interlignes.  N'utilisez pas des tabulations
    ou d'autres caractères de formatage (dans les affichages des
    contextes d'erreurs, les caractères d'interlignes sont
    automatiquement ajoutés pour séparer les niveaux d'un contexte
    comme dans les appels aux fonctions).
   </p><p>
    Raisonnement : les messages ne sont pas nécessairement affichés
    dans un affichage de type terminal.  Dans les interfaces
    graphiques ou les navigateurs, ces instructions de formatage sont,
    au mieux, ignorées.
   </p></div>

### Guillemets { id="ERROR-STYLE-GUIDE-QUOTATION-MARKS" }

<div class="pgContent"><p>
    Les textes en anglais devraient utiliser des guillemets doubles
    quand la mise entre guillemets est appropriée.  Les textes dans
    les autres langues devraient uniformément employer un genre de
    guillemets qui est conforme aux coutumes de publication et à la
    sortie visuelle des autres programmes.
   </p><p>
    Raisonnement : le choix des guillemets doubles sur celui des
    guillemets simples est quelque peu arbitraire mais tend à être
    l'utilisation préférée.  Certains ont suggéré de choisir le type
    de guillemets en fonction du type d'objets des conventions SQL
    (notamment, les chaînes de caractères entre guillemets simples,
    les identifiants entre guillemets doubles).  Mais ceci est un
    point technique à l'intérieur du langage avec lequel beaucoup
    d'utilisateurs ne sont pas familiers ; les conventions SQL ne
    prennent pas en compte les autres genres de termes entre
    guillemets, ne sont pas traduites dans d'autres langues et
    manquent un peu de sens aussi.
   </p></div>

### Utilisation des guillemets { id="ERROR-STYLE-GUIDE-QUOTES" }

<div class="pgContent"><p>
    Utilisez toujours les guillemets pour délimiter les noms de
    fichiers, les identifiants fournis par les utilisateurs, les noms
    de variables de configuration, et les
    autres variables qui peuvent contenir des mots.  Ne les utilisez
    pas pour marquer des variables qui ne contiennent pas de mots (par
    exemple, les noms d'opérateurs).
   </p><p>
    Il y a des fonctions au niveau du serveur qui vont, au besoin,
    mettre entre guillemets leur propre flux de sortie (par exemple,
    <code class="function">format_type_be()</code>).  Ne mettez pas de guillemets
    supplémentaires autour du flux de sortie de ce genre de fonctions.
   </p><p>
    Raisonnement : les objets peuvent avoir un nom qui crée une
    ambiguïté une fois incorporé dans un message. Soyez prudent en
    indiquant où un nom commence et finit.  Mais n'encombrez pas les
    messages avec des guillemets qui ne sont pas nécessaires ou qui
    sont dupliqués.
   </p></div>

### Grammaire et ponctuation { id="ERROR-STYLE-GUIDE-GRAMMAR-PUNCTUATION" }

<div class="pgContent"><p>
    Les règles sont différentes pour les messages d'erreur primaires
    et pour les messages détails/conseils :
   </p><p>
    Messages d'erreur primaires : ne mettez pas en majuscule la
    première lettre.  Ne terminez pas un message avec un point.  Ne
    pensez même pas à finir un message avec un point d'exclamation.
   </p><p>
    Messages détails et conseils : utilisez des phrases complètes et
    toutes terminées par des points. Mettez en majuscule le premier mot
    des phrases. Placez deux espaces après le point si une autre phrase
    suit (pour un texte en anglais... cela pourrait être différent dans une
    autre langue).
   </p><p>
    Chaînes de contexte d'erreur: Ne mettez pas en majuscule la première
    lettre et ne terminez pas la chaîne avec un point. Les chaînes de
    contexte ne sont normalement pas des phrases complètes.
   </p><p>
    Raisonnement : éviter la ponctuation rend plus facile, pour les
    applications clientes, l'intégration du message dans des contextes
    grammaticaux variés. Souvent, les messages primaires ne sont de
    toute façon pas des phrases complètes (et s'ils sont assez longs
    pour être sur plusieurs phrases, ils devraient être divisés en une
    partie primaire et une partie détail). Cependant, les messages
    détails et conseils sont longs et peuvent avoir besoin d'inclure
    de nombreuses phrases. Pour la cohérence, ils devraient suivre le
    style des phrases complètes même s'il y a seulement une phrase.
   </p></div>

### Majuscule contre minuscule { id="ERROR-STYLE-GUIDE-CASE" }

<div class="pgContent"><p>
    Utilisez les minuscules pour les mots d'un message, inclus la
    première lettre d'un message d'erreur primaire.  Utilisez les
    majuscules pour les commandes et les mots-clé SQL s'ils
    apparaissent dans le message.
   </p><p>
    Raisonnement : il est plus facile de rendre toutes les choses plus
    cohérentes au regard de cette façon, puisque certains messages
    sont des phrases complètes et d'autres non.
   </p></div>

### Éviter la voix passive { id="ERROR-STYLE-GUIDE-PASSIVE-VOICE" }

<div class="pgContent"><p>
    Utilisez la voix active. Utilisez des phrases complètes quand il
    y a un sujet (<span class="quote">« <span class="quote">A ne peut pas faire B</span> »</span>). Utilisez le
    style télégramme, sans sujet, si le sujet est le programme
    lui-même ; n'utilisez pas <span class="quote">« <span class="quote">Je</span> »</span> pour le programme.
   </p><p>
    Raisonnement : le programme n'est pas humain. Ne prétendez pas
    autre chose.
   </p></div>

### Présent contre passé { id="ERROR-STYLE-GUIDE-TENSE" }

<div class="pgContent"><p>
    Utilisez le passé si une tentative de faire quelque chose
    échouait, mais pourrait peut-être réussir la prochaine fois
    (peut-être après avoir corriger certains problèmes). Utilisez le
    présent si l'échec est sans doute permanent.
   </p><p>
    Il y a une différence sémantique non triviale entre les phrases de
    la forme :
</p><pre class="programlisting">n'a pas pu ouvrir le fichier "%s": %m</pre><p>
et :
</p><pre class="programlisting">ne peut pas ouvrir le dossier "%s"</pre><p>
    La première forme signifie que la tentative d'ouverture du fichier
    a échoué.  Le message devrait donner une raison comme
    <span class="quote">« <span class="quote">disque plein</span> »</span> ou
    <span class="quote">« <span class="quote">le fichier n'existe pas</span> »</span>. Le passé est approprié
    parce que la prochaine fois le disque peut ne plus être plein ou
    le fichier en question peut exister.
   </p><p>
    La seconde forme indique que la fonctionnalité d'ouvrir le fichier
    nommé n'existe pas du tout dans le programme ou que c'est
    conceptuellement impossible.  Le présent est approprié car la
    condition persistera indéfiniment.
   </p><p>
    Raisonnement : d'accord, l'utilisateur moyen ne sera pas capable
    de tirer de grandes conclusions simplement à partir du temps du
    message mais, puisque la langue nous fournit une grammaire, nous
    devons l'utiliser correctement.
   </p></div>

### Type de l'objet { id="ERROR-STYLE-GUIDE-OBJECT-TYPE" }

<div class="pgContent"><p>
    En citant le nom d'un objet, spécifiez quel genre d'objet c'est.
   </p><p>
    Raisonnement : sinon personne ne saura ce qu'est
    <span class="quote">« <span class="quote">foo.bar.baz</span> »</span>.
   </p></div>

### Crochets { id="ERROR-STYLE-GUIDE-BRACKETS" }

<div class="pgContent"><p>
    Les crochets sont uniquement utilisés (1) dans les synopsis des
    commandes pour indiquer des arguments optionnels ou (2) pour
    indiquer l'indice inférieur d'un tableau.
   </p><p>
    Raisonnement : rien de ce qui ne correspond pas à l'utilisation
    habituelle, largement connue troublera les gens.
   </p></div>

### Assembler les messages d'erreur { id="ERROR-STYLE-GUIDE-ERROR-MESSAGES" }

<div class="pgContent"><p>
   Quand un message inclut du texte produit ailleurs,
   il est intégré dans ce style :
</p><pre class="programlisting">n'a pas pu ouvrir le fichier %s: %m</pre><p>
   </p><p>
    Raisonnement : il serait difficile d'expliquer tous les codes
    d'erreurs possibles pour coller ceci dans une unique phrase douce,
    ainsi une certaine forme de ponctuation est nécessaire.  Mettre le
    texte inclus entre parenthèses a été également suggéré, mais ce
    n'est pas naturel si le texte inclus est susceptible d'être la
    partie la plus importante du message, comme c'est souvent le cas.
   </p></div>

### Raisons pour les erreurs { id="ERROR-STYLE-GUIDE-ERROR-REASONS" }

<div class="pgContent"><p>
    Les messages devraient toujours indiquer la raison pour laquelle
    une erreur s'est produite. Par exemple :
</p><pre class="programlisting">MAUVAIS :  n'a pas pu ouvrir le fichier %s
MEILLEUR : n'a pas pu ouvrir le fichier %s (échec E/S)</pre><p>
    Si aucune raison n'est connue, vous feriez mieux de corriger le code.
   </p></div>

### Nom des fonctions { id="ERROR-STYLE-GUIDE-FUNCTION-NAMES" }

<div class="pgContent"><p>
    N'incluez pas le nom de la routine de rapport dans le texte de
    l'erreur.  Nous avons d'autres mécanismes pour trouver cela quand
    c'est nécessaire et, pour la plupart des utilisateurs, ce n'est pas
    une information utile. Si le texte de l'erreur n'a plus beaucoup
    de sens sans le nom de la fonction, reformulez-le.
</p><pre class="programlisting">+BAD:    pg_strtoint32: error in "z": cannot parse "z"
BETTER: invalid input syntax for type integer: "z"</pre><p>
   </p><p>
    Évitez de mentionner le nom des fonctions appelées, au lieu de
    cela dites ce que le code essayait de faire :
</p><pre class="programlisting">MAUVAIS :  ouvrir() a échoué : %m
MEILLEUR : n'a pas pu ouvrir le fichier %s: %m</pre><p>
    Si cela semble vraiment nécessaire, mentionnez l'appel système
    dans le message détail (dans certains cas, fournir les valeurs
    réelles passées à l'appel système pourrait être une information
    appropriée pour le message détail).
   </p><p>
    Raisonnement : les utilisateurs ne savent pas tout ce que ces
    fonctions font.
   </p></div>

### Mots délicats à éviter { id="ERROR-STYLE-GUIDE-TRICKY-WORDS" }

<div class="pgContent"><p><strong>Incapable. </strong>
    <span class="quote">« <span class="quote">Incapable</span> »</span> est presque la voix passive.  Une
    meilleure utilisation est <span class="quote">« <span class="quote">ne pouvait pas</span> »</span> ou
    <span class="quote">« <span class="quote">ne pourrait pas</span> »</span> selon les cas.
   </p><p><strong>Mauvais. </strong>
    Les messages d'erreur comme <span class="quote">« <span class="quote">mauvais résultat</span> »</span> sont
    vraiment difficile à interpréter intelligemment. Cela est mieux
    d'écrire pourquoi le résultat est <span class="quote">« <span class="quote">mauvais</span> »</span>, par
    exemple, <span class="quote">« <span class="quote">format invalide</span> »</span>.
   </p><p><strong>Illégal. </strong>
    <span class="quote">« <span class="quote">Illégal</span> »</span> représente une violation de la loi, le
    reste est <span class="quote">« <span class="quote">invalide</span> »</span>. Meilleur encore, dites
    pourquoi cela est invalide.
   </p><p><strong>Inconnu. </strong>
    Essayez d'éviter <span class="quote">« <span class="quote">inconnu</span> »</span>.  Considérez
    <span class="quote">« <span class="quote">erreur : réponse inconnue</span> »</span>.  Si vous ne savez pas
    qu'elle est la réponse, comment savez-vous que cela est
    incorrect ? <span class="quote">« <span class="quote">Non reconnu</span> »</span> est souvent un meilleur
    choix.  En outre, assurez-vous d'inclure la valeur pour laquelle il
    y a un problème.
</p><pre class="programlisting">MAUVAIS :  type de nœud inconnu
MEILLEUR : type de nœud non reconnu : 42</pre><p>
   </p><p><strong>Trouver contre Exister. </strong>
    Si le programme emploie un algorithme non trivial pour localiser
    une ressource (par exemple, une recherche de chemin) et que
    l'algorithme échoue, il est juste de dire que le programme n'a pas
    pû <span class="quote">« <span class="quote">trouver</span> »</span> la ressource. D'un autre côté, si
    l'endroit prévu pour la ressource est connu mais que le programme
    ne peut pas accéder à celle-ci, alors dites que la ressource
    n'<span class="quote">« <span class="quote">existe</span> »</span> pas. Utilisez <span class="quote">« <span class="quote">trouvez</span> »</span> dans
    ce cas-là semble faible et embrouille le problème.
   </p><p><strong>May vs. Can vs. Might. </strong>
    <span class="quote">« <span class="quote">May</span> »</span> suggère un droit (par exemple <span class="foreignphrase"><em class="foreignphrase">You may
    borrow my rake.</em></span>) et a peu d'utilité dans la documentation
    et dans les messages d'erreur.
    <span class="quote">« <span class="quote">Can</span> »</span> suggère une capacité (par exemple <span class="foreignphrase"><em class="foreignphrase">I can
    lift that log.</em></span>), et <span class="quote">« <span class="quote">might</span> »</span> suggère une
    possibilité (par exemple <span class="foreignphrase"><em class="foreignphrase">It might rain today.</em></span>).
    Utiliser le bon mot clarifie la signification et aide les traducteurs.
   </p><p><strong>Contractions. </strong>
    Éviter les contractions comme <span class="quote">« <span class="quote">can't</span> »</span> ; utilisez
    <span class="quote">« <span class="quote">cannot</span> »</span> à la place.
   </p><p><strong>Non négatif. </strong>
    Éviter <span class="quote">« <span class="quote">non-negative</span> »</span> car c'est ambigu sur l'acceptation ou
    non de zéro. Il est préférable d'utiliser <span class="quote">« <span class="quote">greater than
    zero</span> »</span> ou <span class="quote">« <span class="quote">greater than or equal to zero</span> »</span>.
   </p></div>

### Orthographe appropriée { id="ERROR-STYLE-GUIDE-SPELLING" }

<div class="pgContent"><p>
    Orthographiez les mots en entier.  Par exemple, évitez :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     spec (NdT : spécification)
    </p></li><li class="listitem"><p>
     stats (NdT : statistiques)
    </p></li><li class="listitem"><p>
     params (NdT : paramètres)
    </p></li><li class="listitem"><p>
     auth (NdT : authentification)
    </p></li><li class="listitem"><p>
     xact (NdT : transaction)
    </p></li></ul></div><p>
   </p><p>
    Raisonnement : cela améliore la cohérence.
   </p></div>

### Adaptation linguistique { id="ERROR-STYLE-GUIDE-LOCALIZATION" }

<div class="pgContent"><p>
    Gardez à l'esprit que les textes des messages d'erreur ont besoin
    d'être traduit en d'autres langues.  Suivez les directives dans la
    <a class="xref" href="nls-programmer.html#NLS-GUIDELINES" title="55.2.2. Guide d'écriture des messages">Section 55.2.2</a> pour éviter de rendre la vie
    difficile aux traducteurs.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="error-message-reporting.html" title="54.2. Reporter les erreurs dans le serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.2. Reporter les erreurs dans le serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 54. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/error-style-guide.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="source-conventions.html" title="54.4. Conventions diverses de codage">54.4. Conventions diverses de codage <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/error-style-guide.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/sources.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
