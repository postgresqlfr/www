---
title: "20.12. Gestion des verrous"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Gestion des verrous</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-locks.html">18</a> / <a href="../17/runtime-config-locks.html">17</a> / <a href="../16/runtime-config-locks.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="runtime-config-client.html" title="20.11. Valeurs par défaut des connexions client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.11. Valeurs par défaut des connexions client</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/runtime-config-locks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme">20.13. Compatibilité de version et de plateforme <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.12\. Gestion des verrous { id="RUNTIME-CONFIG-LOCKS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="GUC-DEADLOCK-TIMEOUT"><span class="term"><code class="varname">deadlock_timeout</code> (<code class="type">integer</code>)</span></dt><dd><a id="id-1.6.7.15.2.1.2.1" class="indexterm"></a><a id="id-1.6.7.15.2.1.2.2" class="indexterm"></a><a id="id-1.6.7.15.2.1.2.3" class="indexterm"></a><p>
        Durée totale d'attente d'un verrou avant de tester une condition de
        verrou mort (<span class="foreignphrase"><em class="foreignphrase">deadlock</em></span>). Le test de
        verrou mort est très coûteux, le serveur ne l'effectue donc pas à
        chaque fois qu'il attend un verrou. Les développeurs supposent (de
        façon optimiste ?) que les verrous morts sont rares dans les
        applications en production et attendent simplement un verrou pendant
        un certain temps avant de lancer une recherche de blocage. Augmenter
        cette valeur réduit le temps perdu en recherches inutiles de verrous
        morts mais retarde la détection de vraies erreurs de verrous morts. Si
        cette valeur est indiquée sans unité, elle est comprise comme un
        nombre de millisecondes. La valeur par défaut est une seconde
        (<code class="literal">1s</code>), ce qui est probablement la plus petite valeur
        pratique. Sur un serveur en pleine charge, elle peut être augmentée.
        Idéalement, ce paramétrage doit dépasser le temps typique d'une
        transaction de façon à augmenter la probabilité qu'un verrou soit
        relâché avant que le processus en attente ne décide de lancer une
        recherche de verrous morts. Seuls les superutilisateurs et les utilisateurs
        disposant des droits <code class="literal">SET</code> adéquats peuvent
        modifier cette configuration.
       </p><p>
        Quand <a class="xref" href="runtime-config-logging.html#GUC-LOG-LOCK-WAITS">log_lock_waits</a> est configuré, ce paramètre
        détermine aussi la durée d'attente avant qu'un message ne soit
        enregistré dans les journaux concernant cette attente. Pour comprendre
        ces délais de verrouillage, il peut être utile de configurer
        <code class="varname">deadlock_timeout</code> à une valeur extraordinairement
        basse.
       </p></dd><dt id="GUC-MAX-LOCKS-PER-TRANSACTION"><span class="term"><code class="varname">max_locks_per_transaction</code> (<code class="type">integer</code>)</span></dt><dd><a id="id-1.6.7.15.2.2.2.1" class="indexterm"></a><p>
        La table des verrous partagés trace les verrous sur
	<code class="varname">max_locks_per_transaction</code> *
	(<a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> +
        <a class="xref" href="runtime-config-resource.html#GUC-MAX-PREPARED-TRANSACTIONS">max_prepared_transactions</a>) objets (c'est-à-dire
	des tables) ; de ce fait, au maximum ce nombre d'objets distincts
	peuvent être verrouillés simultanément. Ce paramètre contrôle le nombre moyen
	de verrous d'objets alloués pour chaque transaction ; des
	transactions individuelles peuvent verrouiller plus d'objets tant
	que l'ensemble des verrous de toutes les transactions tient dans la table
	des verrous. Il <span class="emphasis"><em>ne</em></span> s'agit <span class="emphasis"><em>pas</em></span>
	du nombre de lignes qui peuvent être verrouillées ; cette valeur
	n'a pas de limite. La valeur par défaut,
	64, s'est toujours avérée suffisante par le passé, mais il est
	possible de l'augmenter si des clients accèdent à de nombreuses
	tables différentes au sein d'une unique transaction, par exemple une requête
  sur une table parent ayant de nombreux enfants.
	Ce paramètre ne peut être initialisé qu'au lancement du serveur.
       </p><p>
        Lors de l'exécution d'un serveur en attente, vous devez configurer ce
        paramètre à la même valeur ou à une valeur plus importante que sur le
        serveur primaire. Sinon, des requêtes pourraient ne pas être autorisées
        sur le serveur en attente.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-TRANSACTION"><span class="term"><code class="varname">max_pred_locks_per_transaction</code> (<code class="type">integer</code>)</span></dt><dd><a id="id-1.6.7.15.2.3.2.1" class="indexterm"></a><p>
        La table de verrous de prédicat partagée garde une trace des
        verrous sur
        <code class="varname">max_pred_locks_per_transaction</code> * (<a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> + <a class="xref" href="runtime-config-resource.html#GUC-MAX-PREPARED-TRANSACTIONS">max_prepared_transactions</a>) objets (autrement dit
        tables). Du coup, pas plus que ce nombre d'objets distincts
        peut être verrouillé à un instant. Ce paramètre contrôle le
        nombre moyen de verrous d'objet alloués pour chaque
        transaction ; les transactions individuelles peuvent
        verrouillées plus d'objets à condition que les verrous de toutes
        les transactions tiennent dans la table des verrous. Ce n'est
        <span class="emphasis"><em>pas</em></span> le nombre de lignes qui peuvent être
        verrouillées, cette valeur étant illimitée. La valeur par défaut,
        64, a été généralement suffisante dans les tests mais vous
        pouvez avoir besoin d'augmenter cette valeur si vous avez des
        clients qui touchent beaucoup de tables différentes dans une
        seule transaction sérialisable. Ce paramètre n'est configurable
        qu'au lancement du serveur.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-RELATION"><span class="term"><code class="varname">max_pred_locks_per_relation</code> (<code class="type">integer</code>)
      <a id="id-1.6.7.15.2.4.1.3" class="indexterm"></a>
      </span></dt><dd><p>
        Cela contrôle le nombre de pages ou de lignes d'une unique relation
        peut verrouiller au niveau du prédicat avant que le verrou soit promis
        pour couvrir l'intégralité de la relation.  Des valeurs supérieures ou
        égales à zéro signifient une limite absolue, alors que des valeur
        négatives signifient <a class="xref" href="runtime-config-locks.html#GUC-MAX-PRED-LOCKS-PER-TRANSACTION">max_pred_locks_per_transaction</a> par la valeur absolue de
        ce paramètre.  La valeur par défaut est -2, ce qui permet de conserver
        le comportement des anciennes version de
        <span class="productname">PostgreSQL</span>.
        Ce paramètre peut uniquement être modifié dans le fichier
        <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de
        commande.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-PAGE"><span class="term"><code class="varname">max_pred_locks_per_page</code> (<code class="type">integer</code>)
      <a id="id-1.6.7.15.2.5.1.3" class="indexterm"></a>
      </span></dt><dd><p>
        Ceci contrôle combien de lignes sur une seule page peuvent être
        verrouillées avec prédicat avant que le verrou ne soit promu pour
        couvrir la page complète. La valeur par défaut est 2. Ce paramètre
        peut seulement être configuré dans le fichier
        <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
        serveur.
       </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="runtime-config-client.html" title="20.11. Valeurs par défaut des connexions client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.11. Valeurs par défaut des connexions client</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/runtime-config-locks.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme">20.13. Compatibilité de version et de plateforme <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/runtime-config-locks.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
