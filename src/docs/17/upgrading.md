---
title: "18.6. Mise à jour d'une instance PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Mise à jour d'une instance <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/upgrading.html">18</a> / <strong>17</strong> / <a href="../16/upgrading.html">16</a> / <a href="../15/upgrading.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="server-shutdown.html" title="18.5. Arrêter le serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.5. Arrêter le serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/upgrading.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="preventing-server-spoofing.html" title="18.7. Empêcher l&#x27;usurpation de serveur (spoofing)">18.7. Empêcher l&#x27;usurpation de serveur (spoofing) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.6\. Mise à jour d'une instance <span class="productname">PostgreSQL</span> { id="UPGRADING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="upgrading.html#UPGRADING-VIA-PGDUMPALL">18.6.1. Mettre à jour les données via <span class="application">pg_dumpall</span></a></span></dt><dt><span class="sect2"><a href="upgrading.html#UPGRADING-VIA-PG-UPGRADE">18.6.2. Mettre à jour les données via <span class="application">pg_upgrade</span></a></span></dt><dt><span class="sect2"><a href="upgrading.html#UPGRADING-VIA-REPLICATION">18.6.3. Mettre à jour les données via la réplication</a></span></dt></dl></div><a id="id-1.6.5.9.2" class="indexterm"></a><a id="id-1.6.5.9.3" class="indexterm"></a><p>
   Cette section concerne la mise à jour des données de votre serveur
   d'une version de <span class="productname">PostgreSQL</span> vers une
   version ultérieure.
  </p><p>
   Les numéros de versions actuelles de <span class="productname">PostgreSQL</span>
   se composent d'un numéro de version majeure et mineure. Par exemple, pour le
   numéro de version 10.1, 10 est le numéro de la version majeure et 1 est le
   numéro de la version mineure, ce qui signifie que c'est la première mise à
   jour mineure de la version majeure 10. Pour les versions précédant
   <span class="productname">PostgreSQL</span> 10.0, la numérotation des versions
   est composée de 3 numéros, par exemple 9.5.3. Dans ces cas, la version
   majeure est composée des deux premiers groupes de chiffres du numéro de
   version, par exemple 9.5, et la version mineure est le troisième chiffre,
   par exemple 3, signifiant que c'est la troisième version mineure de la
   version majeure 9.5.
  </p><p>
   Les versions mineures ne changent jamais le format de stockage interne et
   sont toujours compatibles avec les versions mineures précédentes et
   suivantes de la même version majeure. Par exemple, la version 10.1 est
   compatible avec la version 10.0 et la version 10.6. De même, par
   exemple, la version 9.5.3 est compatible avec 9.5.0, 9.5.1 et 9.5.6. Pour
   mettre à jour entre versions compatibles, il suffit de remplacer les
   exécutables lorsque le serveur est arrêté et de redémarrer le serveur.
   Le répertoire de données reste inchangé : les mises à jour mineures sont
   aussi simples que cela.
  </p><p>
   Pour les versions <span class="emphasis"><em>majeures</em></span> de
   <span class="productname">PostgreSQL</span>, le format de stockage interne
   des données est sujet à modification, ce qui complique les mises à
   jour. La méthode traditionnelle de migration des données vers une
   nouvelle version majeure est de sauvegarder puis recharger la base
   de données, même si cela peut être lent. <a class="xref" href="pgupgrade.html" title="pg_upgrade"><span class="refentrytitle"><span class="application">pg_upgrade</span></span></a> est une
   méthode plus rapide. Des méthodes de réplication sont aussi disponibles,
   comme discuté ci-dessus. (Si vous utilisez une version pré-packagée de
   <span class="productname">PostgreSQL</span>, ce dernier pourrait fournir des
   scripts pour vous aider dans les mises à jour de versions majeures.
   Consultez la documentation du paquet pour les détails.)
  </p><p>
   De plus, les nouvelles versions majeures introduisent généralement
   des incompatibilités qui impactent les utilisateurs. Du coup, des
   modifications peuvent être nécessaires sur les applications clientes.
   Tous les changements visibles par les utilisateurs sont listés dans
   les notes de version (<a class="xref" href="release.html" title="Annexe E. Notes de version">Annexe E</a>). Soyez particulièrement
   attentif à la section Migration. Bien que vous puissiez mettre à jour d'une
   version majeure vers une autre sans passer par les versions intermédiaires,
   vous devez lire les notes de version de toutes les versions majeures
   intermédiaires.
  </p><p>
   Les utilisateurs précautionneux testeront leurs applications clientes
   sur la nouvelle version avant de basculer complètement. Du coup, il
   est souvent intéressant de mettre en place des installations parallèles
   des anciennes et nouvelles versions. Lors d'un test d'une mise à jour
   majeure de <span class="productname">PostgreSQL</span>, pensez aux
   différentes catégories suivantes :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Administration</span></dt><dd><p>
      Les fonctionnalités disponibles pour les administrateurs pour
      surveiller et contrôler le serveur s'améliorent fréquemment à
      chaque nouvelle version.
     </p></dd><dt><span class="term">SQL</span></dt><dd><p>
      Cela inclut généralement les nouvelles commandes ou clauses SQL,
      et non pas des changements de comportement sauf si c'est
      spécifiquement précisé dans les notes de version.
     </p></dd><dt><span class="term">API</span></dt><dd><p>
      Les bibliothèques comme <span class="application">libpq</span> se voient
      seulement ajouter de nouvelles fonctionnalités, sauf encore une
      fois si le contraire est mentionné dans les notes de version.
     </p></dd><dt><span class="term">Catalogues systèmes</span></dt><dd><p>
      Les modifications dans les catalogues systèmes affectent seulement
      les outils de gestion des bases de données.
     </p></dd><dt><span class="term">API serveur pour le langage C</span></dt><dd><p>
      Ceci implique des modifications dans l'API des fonctions du moteur
      qui est écrit en C. De telles modifications affectent le code qui
      fait référence à des fonctions du moteur.
     </p></dd></dl></div></div>

### 18\.6\.1\. Mettre à jour les données via <span class="application">pg\_dumpall</span> { id="UPGRADING-VIA-PGDUMPALL" }

<div class="pgContent"><p>
    Une méthode de mise à jour revient à sauvegarder les données d'une version
    majeure de <span class="productname">PostgreSQL</span> et de la recharger dans une
    autre  --  pour cela, vous devez utiliser un outil de sauvegarde
    <span class="emphasis"><em>logique</em></span> comme <span class="application">pg_dumpall</span> ;
    une sauvegarde au niveau système de fichiers ne fonctionnera pas.
    Des vérifications sont faites pour vous empêcher d'utiliser un
    répertoire de données avec une version incompatible de
    <span class="productname">PostgreSQL</span>, donc aucun mal ne sera fait
    si vous essayez de lancer un serveur d'une version majeure sur un
    répertoire de données créé par une autre version majeure.)
   </p><p>
    Il est recommandé d'utiliser les programmes
    <span class="application">pg_dump</span> et
    <span class="application">pg_dumpall</span> provenant de la <span class="emphasis"><em>nouvelle</em></span>
    version de <span class="productname">PostgreSQL</span>, pour bénéficier
    des améliorations apportées à ces programmes. Les versions actuelles
    de ces programmes peuvent lire des données provenant de tout serveur
    dont la version est supérieure ou égale à la 9.2.
   </p><p>
    Ces instructions supposent que votre installation existante se
    trouve dans le répertoire <code class="filename">/usr/local/pgsql</code> et
    que le répertoire des données est
    <code class="filename">/usr/local/pgsql/data</code>. Remplacez ces chemins
    pour correspondre à votre installation.
   </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
      Si vous faites une sauvegarde, assurez-vous que votre base de
      données n'est pas en cours de modification. Cela n'affectera pas
      l'intégrité de la sauvegarde mais les données modifiées ne seront
      évidemment pas incluses. Si nécessaire, modifiez les droits dans
      le fichier <code class="filename">/usr/local/pgsql/data/pg_hba.conf</code>
      (ou équivalent) pour interdire l'accès à tout le monde sauf vous.
      Voir <a class="xref" href="client-authentication.html" title="Chapitre 20. Authentification du client">Chapitre 20</a> pour plus
      d'informations sur le contrôle des accès.
     </p><p>
      <a id="id-1.6.5.9.11.5.1.2.1" class="indexterm"></a>

      Pour sauvegarder votre installation, exécutez la commande
      suivante :
</p><pre class="screen">
<strong class="userinput"><code>pg_dumpall &gt; <em class="replaceable"><code>fichier_en_sortie</code></em></code></strong>
</pre><p>
</p><p>
Pour faire la sauvegarde, vous pouvez utiliser la commande
<span class="application">pg_dumpall</span> de la version en cours
d'exécution ; voir <a class="xref" href="backup-dump.html#BACKUP-DUMP-ALL" title="25.1.2. Utilisation de pg_dumpall">Section 25.1.2</a> pour plus de détails. Néanmoins,
pour de meilleurs résultats, essayez
d'utiliser la commande <span class="application">pg_dumpall</span>
provenant de la version 17.11 de
<span class="productname">PostgreSQL</span>, car cette version contient
des corrections de bugs et des améliorations par rapport aux
anciennes versions. Bien que ce conseil puisse sembler étonnant, étant
donné que vous n'avez pas encore été la nouvelle version, il est
conseillé de le suivre si vous souhaitez installer la nouvelle
version en parallèle de l'ancienne. Dans ce cas, vous pouvez
terminer l'installation normalement et transférer les données plus
tard. Cela diminuera aussi le temps d'immobilisation.
</p></li><li class="step"><p>
Arrêtez l'ancien serveur :
</p><pre class="screen">
<strong class="userinput"><code>pg_ctl stop</code></strong>
</pre><p>
Sur les systèmes qui lancent <span class="productname">PostgreSQL</span>
au démarrage, il existe probablement un script de démarrage qui
fera la même chose. Par exemple, sur un système <span class="systemitem">Red Hat Linux</span>, cette commande
pourrait fonctionner :
</p><pre class="screen">
<strong class="userinput"><code>/etc/rc.d/init.d/postgresql stop</code></strong>
</pre><p>
Voir <a class="xref" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place">Chapitre 18</a> pour des détails sur le lancement
et l'arrêt d'un serveur.
</p></li><li class="step"><p>
Lors de la restauration de la sauvegarde, renommez ou supprimez l'ancien
répertoire d'installation si ce n'est pas spécifique à la version. Il
est préférable de le renommer car, en cas de problème, vous pourrez le
récupérer. Garder en tête que le répertoire peut prendre beaucoup d'espace
disque. Pour renommer le répertoire, utilisez une commande comme
celle-ci :
</p><pre class="screen">
<strong class="userinput"><code>mv /usr/local/pgsql /usr/local/pgsql.old</code></strong>
</pre><p>
(Assurez-vous de déplacer le répertoire en un seul coup, pour que
les chemins relatifs restent inchangés.)
</p></li><li class="step"><p>
Installez la nouvelle version de <span class="productname">PostgreSQL</span>
comme indiqué dans <span class="phrase">la section suivante</span>
<span class="phrase"><a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a></span>.
</p></li><li class="step"><p>
Créez une nouvelle instance de bases de données si nécessaire.
Rappelez-vous que vous devez exécuter ces commandes une fois
connecté en tant que l'utilisateur de bases de données (que vous
devez déjà avoir si vous faites une mise à jour).
</p><pre class="programlisting">
<strong class="userinput"><code>/usr/local/pgsql/bin/initdb -D /usr/local/pgsql/data</code></strong>
</pre><p>
</p></li><li class="step"><p>
Restaurez vos modifications dans les fichiers
<code class="filename">pg_hba.conf</code> et
<code class="filename">postgresql.conf</code>.
</p></li><li class="step"><p>
Démarrez le serveur de bases de données, en utilisant encore une
fois l'utilisateur de bases de données :
</p><pre class="programlisting">
<strong class="userinput"><code>/usr/local/pgsql/bin/postgres -D /usr/local/pgsql/data</code></strong>
</pre><p>
</p></li><li class="step"><p>
Enfin, restaurez vos données à partir de votre sauvegarde :
</p><pre class="screen">
<strong class="userinput"><code>/usr/local/pgsql/bin/psql -d postgres -f <em class="replaceable"><code>outputfile</code></em></code></strong>
</pre><p>
en utilisant le <span class="emphasis"><em>nouveau</em></span> <span class="application">psql</span>.
</p></li></ol></div><p>
Il est possible de parvenir à une immobilisation moins longue en
installant le nouveau serveur dans un autre répertoire et en
exécutant l'ancien et le nouveau serveur, en parallèle, sur des
ports différents. Vous pouvez ensuite utiliser quelque chose
comme :

</p><pre class="programlisting">
pg_dumpall -p 5432 | psql -d postgres -p 5433
</pre><p>
pour transférer vos données.
</p></div>

### 18\.6\.2\. Mettre à jour les données via <span class="application">pg\_upgrade</span> { id="UPGRADING-VIA-PG-UPGRADE" }

<div class="pgContent"><p>
Le module <a class="xref" href="pgupgrade.html" title="pg_upgrade"><span class="refentrytitle"><span class="application">pg_upgrade</span></span></a> permet la mise à jour en ligne
d'une installation d'une version majeure de
<span class="productname">PostgreSQL</span> vers une autre. Les mises à jour se
font en quelques minutes, notamment avec le mode <code class="option">--link</code>.
Il requiert les mêmes étapes que pour <span class="application">pg_dumpall</span>
ci-dessus, autrement dit lancer/arrêter le serveur, lancer
<span class="application">initdb</span>.  La <a class="link" href="pgupgrade.html" title="pg_upgrade">documentation</a> de <span class="application">pg_upgrade</span>
surligne les étapes nécessaires.
</p></div>

### 18\.6\.3\. Mettre à jour les données via la réplication { id="UPGRADING-VIA-REPLICATION" }

<div class="pgContent"><p>
Il est aussi possible d'utiliser des méthodes de réplication logique
pour créer un serveur secondaire
avec une version plus récente de <span class="productname">PostgreSQL</span>.
C'est possible car la réplication logique permet une réplication entre des
versions majeures différentes de
<span class="productname">PostgreSQL</span>. Le secondaire peut se trouver sur
le même serveur ou sur un autre. Une fois qu'il est synchronisé
avec le serveur primaire (qui utilise toujours l'ancienne version de
<span class="productname">PostgreSQL</span>), vous pouvez basculer le
serveur primaire sur le nouveau serveur et arrêter l'ancien primaire.
Ce type de bascule fait que l'arrêt requis pour la mise à jour se
mesure seulement en secondes.
</p><p>
Cette méthode de mise à jour peut être mise en œuvre avec la réplication
logique intégrée comme avec des outils de réplication logique tels que
<span class="productname">pglogical</span>, <span class="productname">Slony</span>,
<span class="productname">Londiste</span>, et <span class="productname">Bucardo</span>.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="server-shutdown.html" title="18.5. Arrêter le serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.5. Arrêter le serveur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/upgrading.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="preventing-server-spoofing.html" title="18.7. Empêcher l&#x27;usurpation de serveur (spoofing)">18.7. Empêcher l&#x27;usurpation de serveur (spoofing) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/upgrading.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
