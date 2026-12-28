---
title: "5. Lignes de conduite pour les rapports de bogues"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="preface.html">Préface</a></span> » <span class="breadcrumb-node">Lignes de conduite pour les rapports de bogues</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/bogue-reporting.html">17</a> / <a href="../16/bogue-reporting.html">16</a> / <a href="../15/bogue-reporting.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="resources.html" title="4. Pour plus d&#x27;informations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 4. Pour plus d&#x27;informations</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="preface.html" title="Préface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/bogue-reporting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial.html" title="Partie I. Tutoriel">Partie I. Tutoriel <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\. Lignes de conduite pour les rapports de bogues { id="BOGUE-REPORTING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="bogue-reporting.html#BUG-REPORTING-IDENTIFYING-BUGS">5.1. Identifier les bogues</a></span></dt><dt><span class="sect2"><a href="bogue-reporting.html#BUG-REPORTING-WHAT-TO-REPORT">5.2. Que rapporter ?</a></span></dt><dt><span class="sect2"><a href="bogue-reporting.html#BUG-REPORTING-WHERE-TO-REPORT-BUGS">5.3. Où rapporter des bogues ?</a></span></dt></dl></div><p>
  Lorsque vous trouvez un bogue dans <span class="productname">PostgreSQL</span>,
  nous voulons en entendre parler. Vos rapports de bogues jouent un rôle
  important pour rendre <span class="productname">PostgreSQL</span> plus fiable, car
  même avec la plus grande attention, nous ne pouvons pas garantir que chaque
  partie de <span class="productname">PostgreSQL</span> fonctionnera sur toutes les
  plates-formes et dans toutes les circonstances.
 </p><p>
  Les suggestions suivantes ont pour but de vous former à la saisie d'un
  rapport de bogue qui pourra ensuite être géré de façon efficace. Il n'est
  pas requis de les suivre, mais ce serait à l'avantage de tous.
 </p><p>
  Nous ne pouvons pas promettre de corriger tous les bogues immédiatement. Si
  le bogue est évident, critique ou affecte un grand nombre d'utilisateurs, il
  y a de grandes chances pour que quelqu'un s'en charge. Il se peut que nous
  vous demandions d'utiliser une version plus récente pour vérifier si le bogue
  est toujours présent. Ou nous pourrions décider que le bogue ne peut être
  corrigé avant qu'une réécriture massive, que nous avions planifiée, ne soit
  faite. Ou peut-être est-ce trop difficile et que des choses plus importantes
  nous attendent. Si vous avez besoin d'aide immédiatement, envisagez
  l'obtention d'un contrat de support commercial.
 </p></div>

### 5\.1\. Identifier les bogues { id="BUG-REPORTING-IDENTIFYING-BUGS" }

<div class="pgContent"><p>
   Avant de rapporter un bogue, merci de lire et relire la documentation pour
   vérifier que vous pouvez réellement faire ce que vous essayez de faire. Si
   ce n'est pas clair, rapportez-le aussi ; c'est un bogue dans la
   documentation. S'il s'avère que le programme fait différemment de ce
   qu'indique la documentation, c'est un bogue. Ceci peut inclure les
   circonstances suivantes, sans s'y limiter :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Un programme se terminant avec un signal fatal ou un message d'erreur du
      système d'exploitation qui indiquerait un problème avec le programme.
      (Un contre-exemple pourrait être le message <span class="quote">« <span class="quote">disk full</span> »</span>,
      disque plein, car vous devez le régler vous-même.)
     </p></li><li class="listitem"><p>
      Un programme produit une mauvaise sortie pour une entrée donnée.
     </p></li><li class="listitem"><p>
      Un programme refuse d'accepter une entrée valide (c'est-à-dire telle que
      définie dans la documentation).
     </p></li><li class="listitem"><p>
      Un programme accepte une entrée invalide sans information ou message
      d'erreur. Mais gardez en tête que votre idée d'entrée invalide pourrait
      être notre idée d'une extension ou d'une compatibilité avec les
      pratiques traditionnelles.
     </p></li><li class="listitem"><p>
      <span class="productname">PostgreSQL</span> échoue à la compilation, à la
      construction ou à l'installation suivant les instructions des plates-formes
      supportées.
     </p></li></ul></div><p>

   Ici, <span class="quote">« <span class="quote">programme</span> »</span> fait référence à un exécutable, pas au moteur
   du serveur.
  </p><p>
   Une lenteur ou une absorption des ressources n'est pas nécessairement un
   bogue. Lisez la documentation ou demandez sur une des listes de discussion
   de l'aide concernant l'optimisation de vos applications. Ne pas se
   conformer au standard <acronym class="acronym">SQL</acronym> n'est pas nécessairement un
   bogue, sauf si une telle conformité est indiquée explicitement.
  </p><p>
   Avant de continuer, vérifiez sur la liste des choses à faire ainsi que dans
   la FAQ pour voir si votre bogue n'est pas déjà connu. Si vous n'arrivez pas à
   décoder les informations sur la liste des choses à faire, écrivez un rapport.
   Le minimum que nous puissions faire est de rendre cette liste plus claire.
  </p></div>

### 5\.2\. Que rapporter ? { id="BUG-REPORTING-WHAT-TO-REPORT" }

<div class="pgContent"><p>
   Le point le plus important à se rappeler avec les rapports de bogues est de
   donner tous les faits et seulement les faits. Ne spéculez pas sur ce que vous
   pensez qui ne va pas, sur ce qu'<span class="quote">« <span class="quote">il semble faire</span> »</span> ou sur quelle
   partie le programme a une erreur. Si vous n'êtes pas familier avec
   l'implémentation, vous vous tromperez probablement et vous ne nous aiderez
   pas. Et même si vous avez raison, des explications complètes sont un bon
   supplément, mais elles ne doivent pas se substituer aux faits. Si nous pensons
   corriger le bogue, nous devons toujours le reproduire nous-mêmes. Rapporter
   les faits stricts est relativement simple (vous pouvez probablement
   copier/coller à partir de l'écran) mais, trop souvent, des détails importants
   sont oubliés parce que quelqu'un a pensé qu'ils n'avaient pas d'importance ou
   que le rapport serait compris.
  </p><p>
   Les éléments suivants devraient être fournis avec chaque rapport de
   bogue :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      La séquence exacte des étapes nécessaires pour reproduire le problème
      <span class="emphasis"><em>à partir du lancement du programme</em></span>. Ceci devrait se
      suffire ; il n'est pas suffisant d'envoyer une simple instruction
      <code class="command">SELECT</code> sans les commandes <code class="command">CREATE
       TABLE</code> et <code class="command">INSERT</code> qui ont précédé, si la
      sortie devait dépendre des données contenues dans les tables. Nous
      n'avons pas le temps de comprendre le schéma de votre base de données. Si
      nous sommes supposés créer nos propres données, nous allons probablement
      ne pas voir le problème.
     </p><p>
      Le meilleur format pour un test suite à un problème relatif à SQL est un
      fichier qui peut être lancé via l'interface
      <span class="application">psql</span> et qui montrera le problème.
      (Assurez-vous de ne rien avoir dans votre fichier de lancement
      <code class="filename">~/.psqlrc</code>.) Un moyen facile pour créer ce fichier
      est d'utiliser <span class="application">pg_dump</span> pour récupérer les
      déclarations des tables ainsi que les données nécessaires pour mettre en
      place la scène. Il ne reste plus qu'à ajouter la requête posant problème.
      Vous êtes encouragé à minimiser la taille de votre exemple, mais ce n'est
      pas une obligation. Si le bogue est reproductible, nous le trouverons de
      toute façon.
     </p><p>
      Si votre application utilise une autre interface client, telle que
      <span class="application">PHP</span>, alors essayez d'isoler le problème aux
      requêtes erronées. Nous n'allons certainement pas mettre en place un
      serveur web pour reproduire votre problème. Dans tous les cas,
      rappelez-vous d'apporter les fichiers d'entrée exacts ; n'essayez pas
      de deviner que le problème se pose pour les <span class="quote">« <span class="quote">gros fichiers</span> »</span>,
      pour les <span class="quote">« <span class="quote">bases de données de moyenne taille</span> »</span>, etc., car
      cette information est trop inexacte, subjective pour être utile.
     </p></li><li class="listitem"><p>
      La sortie que vous obtenez. Merci de ne pas dire que cela <span class="quote">« <span class="quote">ne
       fonctionne pas</span> »</span> ou s'est <span class="quote">« <span class="quote">arrêté brutalement</span> »</span>. S'il
      existe un message d'erreur, montrez-le même si vous ne le comprenez pas.
      Si le programme se termine avec une erreur du système d'exploitation,
      dites-le. Même si le résultat de votre test est un arrêt brutal du
      programme ou un autre souci évident, il pourrait ne pas survenir sur
      notre plateforme. Le plus simple est de copier directement la sortie du
      terminal, si possible.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Si vous rapportez un message d'erreur, merci d'obtenir la forme la plus
       verbeuse de ce message. Avec <span class="application">psql</span>, exécutez
       <code class="literal">\set VERBOSITY verbose</code> avant tout. Si vous récupérez
       le message des traces du serveur, initialisez la variable d'exécution
       <a class="xref" href="runtime-config-logging.html#GUC-LOG-ERROR-VERBOSITY">log_error_verbosity</a> avec <code class="literal">verbose</code>
       pour que tous les détails soient tracés.
      </p></div><div class="note"><h3 class="title">Note</h3><p>
       Dans le cas d'erreurs fatales, le message d'erreur rapporté par le client
       pourrait ne pas contenir toutes les informations disponibles. Jetez aussi
       un œil aux traces du serveur de la base de données. Si vous ne
       conservez pas les traces de votre serveur, c'est le bon moment pour
       commencer à le faire.
      </p></div></li><li class="listitem"><p>
      Il est très important de préciser ce que vous attendez en sortie. Si
      vous écrivez uniquement <span class="quote">« <span class="quote">Cette commande m'a donné cette
       réponse.</span> »</span> ou <span class="quote">« <span class="quote">Ce n'est pas ce que j'attendais.</span> »</span>,
      nous pourrions le lancer nous-mêmes, analyser la sortie et penser que tout
      est correct, car cela correspond exactement à ce que nous attendions. Nous
      ne devrions pas avoir à passer du temps pour décoder la sémantique exacte
      de vos commandes. Tout spécialement, ne vous contentez pas de dire que
      <span class="quote">« <span class="quote">Ce n'est pas ce que SQL spécifie/Oracle fait.</span> »</span> Rechercher le
      comportement correct à partir de <acronym class="acronym">SQL</acronym> n'est pas
      amusant et nous ne connaissons pas le comportement de tous les autres
      serveurs de bases de données relationnelles. (Si votre problème est un arrêt
      brutal du serveur, vous pouvez évidemment omettre cet élément.)
     </p></li><li class="listitem"><p>
      Toutes les options en ligne de commande ainsi que les autres options de
      lancement incluant les variables d'environnement ou les fichiers de
      configuration que vous avez modifiées. Encore une fois, soyez exact. Si
      vous utilisez une distribution prépackagée qui lance le serveur au
      démarrage, vous devriez essayer de retrouver ce que cette distribution
      fait.
     </p></li><li class="listitem"><p>
      Tout ce que vous avez fait de différent à partir des instructions
      d'installation.
     </p></li><li class="listitem"><p>
      La version de <span class="productname">PostgreSQL</span>. Vous pouvez lancer
      la commande <code class="literal">SELECT version();</code> pour trouver la version
      du serveur sur lequel vous êtes connecté. La plupart des exécutables
      disposent aussi d'une option <code class="option">--version</code> ;
      <code class="literal">postgres --version</code> et <code class="literal">psql --version</code>
      devraient au moins fonctionner. Si la fonction ou les options n'existent
      pas, alors votre version est bien trop ancienne et vous devez mettre à
      jour. Si vous avez lancé une version préparée sous forme de paquets, tels
      que les RPM, dites-le en incluant la sous-version que le paquet pourrait
      avoir. Si vous êtes sur une version Git, mentionnez-le en indiquant le
      hachage du commit.
     </p><p>
      Si votre version est antérieure à la 18.6, nous allons certainement
      vous demander de mettre à jour. Beaucoup de corrections de bogues et
      d'améliorations sont apportées dans chaque nouvelle version, donc il est
      bien possible qu'un bogue rencontré dans une ancienne version de
      <span class="productname">PostgreSQL</span> soit déjà corrigé. Nous ne
      fournissons qu'un support limité pour les sites utilisant d'anciennes
      versions de <span class="productname">PostgreSQL</span> ; si vous avez
      besoin de plus de support que ce que nous fournissons, considérez
      l'acquisition d'un contrat de support commercial.
     </p><p>
     </p></li><li class="listitem"><p>
      Informations sur la plateforme. Ceci inclut le nom du noyau et sa
      version, bibliothèque C, processeur, mémoires et ainsi de suite. Dans la
      plupart des cas, il est suffisant de préciser le vendeur et la version,
      mais ne supposez pas que tout le monde sait ce que <span class="quote">« <span class="quote">Debian</span> »</span>
      contient ou que tout le monde utilise des x86_64. Si vous avez des problèmes
      à l'installation, des informations sur l'ensemble des outils de votre
      machine (compilateurs, <code class="command">make</code>, etc.) sont aussi
      nécessaires.
     </p></li></ul></div><p>

   N'ayez pas peur si votre rapport de bogue devient assez long. C'est un fait.
   Il est préférable de rapporter tous les faits la première fois plutôt que
   nous ayons à vous tirer les vers du nez. D'un autre côté, si vos fichiers
   d'entrée sont trop gros, il est préférable de demander si quelqu'un souhaite
   s'y plonger. Voici un <a class="ulink" href="https://www.chiark.greenend.org.uk/~sgtatham/bugs.html" target="_top">article</a>
   qui donne quelques autres conseils sur les rapports de bogues.
  </p><p>
   Ne passez pas tout votre temps à vous demander quelles modifications apporter
   pour que le problème s'en aille. Ceci ne nous aidera probablement pas à le
   résoudre. S'il arrive que le bogue ne puisse pas être corrigé immédiatement,
   vous aurez toujours l'opportunité de chercher ceci et de partager vos
   trouvailles. De même, encore une fois, ne perdez pas votre temps à deviner
   pourquoi le bogue existe. Nous le trouverons assez rapidement.
  </p><p>
   Lors de la rédaction d'un rapport de bogue, merci de choisir une terminologie
   qui ne laisse pas place aux confusions. Le paquet logiciel en totalité est
   appelé <span class="quote">« <span class="quote">PostgreSQL</span> »</span>, quelquefois <span class="quote">« <span class="quote">Postgres</span> »</span> en
   court. Si vous parlez spécifiquement du serveur, mentionnez-le, mais ne dites
   pas seulement <span class="quote">« <span class="quote">PostgreSQL a planté</span> »</span>. Un arrêt brutal d'un seul
   processus serveur est assez différent de l'arrêt brutal du
   <span class="quote">« <span class="quote">postgres</span> »</span> père ; merci de ne pas dire que <span class="quote">« <span class="quote">le
    serveur a planté</span> »</span> lorsque vous voulez dire qu'un seul processus s'est
   arrêté, ni vice versa. De plus, les programmes clients tels que l'interface
   interactive <span class="quote">« <span class="quote"><span class="application">psql</span></span> »</span> sont complètement
   séparés du moteur. Essayez d'être précis sur la provenance du problème :
   client ou serveur.
  </p></div>

### 5\.3\. Où rapporter des bogues ? { id="BUG-REPORTING-WHERE-TO-REPORT-BUGS" }

<div class="pgContent"><p>
   En général, envoyez vos rapports de bogue à la liste de discussion des
   rapports de bogue (<code class="email">&lt;<a class="email" href="mailto:pgsql-bogues@lists.postgresql.org">pgsql-bogues@lists.postgresql.org</a>&gt;</code>). Nous vous
   demandons d'utiliser un sujet descriptif pour votre courrier électronique,
   par exemple une partie du message d'erreur.
  </p><p>
   Une autre méthode consiste à remplir le formulaire web disponible sur le
   <a class="ulink" href="https://www.postgresql.org/account/submitbug" target="_top">site web</a> du projet. Saisir
   un rapport de bogue de cette façon fait que celui-ci est envoyé à la liste
   de discussion <code class="email">&lt;<a class="email" href="mailto:pgsql-bogues@lists.postgresql.org">pgsql-bogues@lists.postgresql.org</a>&gt;</code>.
  </p><p>
   Si votre rapport de bogue a des implications sur la sécurité et que vous
   préféreriez qu'il ne soit pas immédiatement visible dans les archives
   publiques, ne l'envoyez pas sur <code class="literal">pgsql-bugs</code>. Les problèmes
   de sécurité peuvent être rapportés de façon privée sur
   <code class="email">&lt;<a class="email" href="mailto:security@lists.postgresql.org">security@lists.postgresql.org</a>&gt;</code>.
  </p><p>
   N'envoyez pas de rapports de bogue aux listes de discussion des utilisateurs,
   comme <code class="email">&lt;<a class="email" href="mailto:pgsql-sql@lists.postgresql.org">pgsql-sql@lists.postgresql.org</a>&gt;</code> ou
   <code class="email">&lt;<a class="email" href="mailto:pgsql-general@lists.postgresql.org">pgsql-general@lists.postgresql.org</a>&gt;</code>. Ces listes de discussion
   servent à répondre aux questions des utilisateurs et les abonnés ne
   souhaitent pas recevoir de rapports de bogue. Plus important, ils ont peu
   de chance de les corriger.
  </p><p>
   De même, n'envoyez <span class="emphasis"><em>pas</em></span> vos rapports de bogue à la liste
   de discussion des développeurs <code class="email">&lt;<a class="email" href="mailto:pgsql-hackers@lists.postgresql.org">pgsql-hackers@lists.postgresql.org</a>&gt;</code>.
   Cette liste sert aux discussions concernant le développement de
   <span class="productname">PostgreSQL</span> et il serait bon de conserver les
   rapports de bogue séparément. Nous pourrions choisir de discuter de votre
   rapport de bogue sur <code class="literal">pgsql-hackers</code> si le problème
   nécessite que plus de personnes s'en occupent.
  </p><p>
   Si vous avez un problème avec la documentation, le meilleur endroit pour le
   rapporter est la liste de discussion pour la documentation
   <code class="email">&lt;<a class="email" href="mailto:pgsql-docs@lists.postgresql.org">pgsql-docs@lists.postgresql.org</a>&gt;</code>. Soyez précis sur la partie de la
   documentation qui vous déplaît.
  </p><p>
   Si votre bogue concerne un problème de portabilité sur une plateforme non
   supportée, envoyez un courrier électronique à
   <code class="email">&lt;<a class="email" href="mailto:pgsql-hackers@lists.postgresql.org">pgsql-hackers@lists.postgresql.org</a>&gt;</code>, pour que nous puissions
   travailler sur le portage de <span class="productname">PostgreSQL</span> sur votre
   plateforme.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Malheureusement, à cause du grand nombre de pourriels
    (<span class="foreignphrase"><em class="foreignphrase">spam</em></span>), toutes les
    adresses de courrier électronique ci-dessus sont modérées sauf si vous
    vous êtes abonné. Ceci signifie qu'il y aura un certain délai avant que
    l'email ne soit délivré. Si vous souhaitez souscrire aux listes, merci de
    visiter <a class="ulink" href="https://lists.postgresql.org/" target="_top">https://lists.postgresql.org/</a> pour les
    instructions.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="resources.html" title="4. Pour plus d&#x27;informations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 4. Pour plus d&#x27;informations</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="preface.html" title="Préface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/bogue-reporting.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial.html" title="Partie I. Tutoriel">Partie I. Tutoriel <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/bogue-reporting.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li></ul></div></div>
