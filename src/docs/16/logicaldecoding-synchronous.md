---
title: "49.8. Support de la réplication synchrone pour le décodage logique"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="logicaldecoding.html">Décodage logique (Logical Decoding)</a></span> » <span class="breadcrumb-node">Support de la réplication synchrone pour le décodage logique</span><div class="supported-versions">Supported Versions: <a href="../18/logicaldecoding-synchronous.html">18</a> / <a href="../17/logicaldecoding-synchronous.html">17</a> / <strong>16</strong> / <a href="../15/logicaldecoding-synchronous.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logicaldecoding-writer.html" title="49.7. Écrivains de sortie de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.7. Écrivains de sortie de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/logicaldecoding-synchronous.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique">49.9. Envoi en flux de grosses transactions pour le décodage logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 49\.8\. Support de la réplication synchrone pour le décodage logique { id="LOGICALDECODING-SYNCHRONOUS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-OVERVIEW">49.8.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="logicaldecoding-synchronous.html#LOGICALDECODING-SYNCHRONOUS-CAVEATS">49.8.2. Mises en garde</a></span></dt></dl></div></div>

### 49\.8\.1\. Aperçu { id="LOGICALDECODING-SYNCHRONOUS-OVERVIEW" }

<div class="pgContent"><p>
    Le décodage logique peut être utilisé pour construire des solutions de
    <a class="link" href="warm-standby.html#SYNCHRONOUS-REPLICATION" title="27.2.8. Réplication synchrone">réplication synchrone</a> avec
    la même interface utilisateur que la réplication synchrone de la <a class="link" href="warm-standby.html#STREAMING-REPLICATION" title="27.2.5. Réplication en flux">réplication par flux</a>. Pour cela,
    l'interface de réplication en flux (voir <a class="xref" href="logicaldecoding-walsender.html" title="49.3. Interface du protocole de réplication par flux">Section 49.3</a>) doit être utilisée pour renvoyer
    par flux les données. Les clients doivent envoyer des messages
    <code class="literal">Standby status update (F)</code> (voir <a class="xref" href="protocol-replication.html" title="55.4. Protocole de réplication en flux">Section 55.4</a>), tout comme le font les clients de
    réplication par flux.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Un réplica synchrone recevant des changements grâce au décodage logique
     fonctionnera dans le cadre d'une seule base de données. Puisque, à
     l'opposé de cela, <em class="parameter"><code>synchronous_standby_names</code></em> est
     actuellement commun à toutes les instances, cela signifie que cette
     technique ne marchera pas convenablement si plus d'une base de
     l'instance est utilisée activement.
    </p></div></div>

### 49\.8\.2\. Mises en garde { id="LOGICALDECODING-SYNCHRONOUS-CAVEATS" }

<div class="pgContent"><p>
    Dans une configuration de réplication synchrone, un verrou deadlock peut
    survenir si la transaction a verrouillé les tables du catalogue de façon
    exclusive. Voir <a class="xref" href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES" title="49.6.2. Capacités">Section 49.6.2</a> pour des
    informations sur les tables du catalogue utilisateur catalog tables. Ceci
    survient parce que le décodage logique des transactions peut verrouiller
    les tables du catalogue pour y accéder. Pour éviter ceci, les
    utilisateurs doivent s'empêcher de prendre un verrou exclusif sur les
    tables du catalogue. Ceci peut arriver dans les cas suivants :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Lancer une commande <code class="command">LOCK</code> exclusive sur
       <code class="structname">pg_class</code> dans une transaction ;
      </p></li><li class="listitem"><p>
       Exécuter une commande <code class="command">CLUSTER</code> sur
       <code class="structname">pg_class</code> dans une transaction ;
      </p></li><li class="listitem"><p>
       <code class="command">PREPARE TRANSACTION</code> après une commande
       <code class="command">LOCK</code> sur <code class="structname">pg_class</code> et
       autoriser le décodage logique des transactions en deux phases ;
      </p></li><li class="listitem"><p>
       <code class="command">PREPARE TRANSACTION</code> après une commande
       <code class="command">CLUSTER</code> sur <code class="structname">pg_trigger</code> et
       autoriser le décodage logique des transactions en deux phases. Ceci
       amènera un deadlock seulement quand la table publiée a un trigger ;
      </p></li><li class="listitem"><p>
       Exécuter une commande <code class="command">TRUNCATE</code> sur une table du
       catalogue dans une transaction.
      </p></li></ul></div><p>

    Notez que ces commandes pouvant causer des deadlocks s'appliquent non
    seulement aux tables du catalogue système indiquées explicitement mais
    aussi aux autres tables du catalogue utilisateur.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logicaldecoding-writer.html" title="49.7. Écrivains de sortie de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 49.7. Écrivains de sortie de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logicaldecoding.html" title="Chapitre 49. Décodage logique (Logical Decoding)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/logicaldecoding-synchronous.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logicaldecoding-streaming.html" title="49.9. Envoi en flux de grosses transactions pour le décodage logique">49.9. Envoi en flux de grosses transactions pour le décodage logique <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/logicaldecoding-synchronous.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logicaldecoding.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
