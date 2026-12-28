---
title: "18.11. Connexions TCP/IP sécurisées avec des tunnels ssh tunnels"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Connexions TCP/IP sécurisées avec des tunnels
<span class="application">ssh</span> tunnels</span><div class="supported-versions">Supported Versions: <a href="../18/ssh-tunnels.html">18</a> / <strong>17</strong> / <a href="../16/ssh-tunnels.html">16</a> / <a href="../15/ssh-tunnels.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="gssapi-enc.html" title="18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ssh-tunnels.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-log-registration.html" title="18.12. Enregistrer le journal des événements sous Windows">18.12. Enregistrer le journal des événements sous Windows <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.11\. Connexions TCP/IP sécurisées avec des tunnels <span class="application">ssh</span> tunnels { id="SSH-TUNNELS" }

<div class="pgContent"><a id="id-1.6.5.14.2" class="indexterm"></a><p>
Il est possible d'utiliser <span class="application">ssh</span> pour chiffrer la
connexion réseau entre les clients et un serveur
<span class="productname">PostgreSQL</span>. Réalisé correctement, ceci fournit une
connexion réseau sécurisée, y compris pour les clients non SSL.
</p><p>
Tout d'abord, assurez-vous qu'un serveur <span class="application">ssh</span> est
en cours d'exécution sur la même machine que le serveur
<span class="productname">PostgreSQL</span> et que vous pouvez vous connecter via
<code class="command">ssh</code> en tant qu'un utilisateur quelconque. Ensuite, vous
pouvez établir un tunnel sécurisé vers le serveur distant. Un tunnel
sécurisé écoute sur un port local et envoie tout le trafic vers un port de
la machine distante. Le trafic envoyé vers le port distant peut arriver sur
son adresse <code class="literal">localhost</code> ou vers une autre adresse liée si
désirée , il n'apparaît pas comme venant de votre machine locale.
Cette commande crée un tunnel sécurisé de la machine cliente vers la
machine distante
<code class="literal">foo.com</code> :
</p><pre class="programlisting">ssh -L 63333:localhost:5432 joe@foo.com</pre><p>
   Le premier numéro de l'argument <code class="option">-l</code>, 63333, est le numéro
   de port local du tunnel ; cela peut être tout port inutilisé. (IANA
   réserve les ports 49152 à 65535 pour une utilisation privée.) Le nom ou
   l'adresse IP après ça est l'adresse distante liée à laquelle vous vous
   connectez, par exemple <code class="literal">localhost</code>, ce qui est la valeur
   par défaut. Le deuxième nombre, 5432, est la fin distante du tunnel,
   autrement dit le numéro de port du serveur de bases de données. Pour vous
   connecter au serveur en utilisant ce tunnel, vous vous connectez au port
   63333 de la machine locale :
</p><pre class="programlisting">psql -h localhost -p 63333 postgres</pre><p>
   Sur le serveur de bases de données, il semblera que vous êtes l'utilisateur
   <code class="literal">joe</code> sur l'hôte <code class="literal">foo.com</code> en vous
   connectant à l'adresse liée <code class="literal">localhost</code> dans ce contexte,
   et il utilisera la procédure d'authentification configurée pour les
   connexions de cet utilisateur et de cet hôte. Notez que le serveur ne
   pensera pas que la connexion est chiffrée avec SSL car, en effet, elle
   n'est pas chiffrée entre le serveur <span class="application">SSH</span> et le
   serveur <span class="productname">PostgreSQL</span>. Cela ne devrait pas poser un
   risque de sécurité supplémentaire parce que les deux serveurs sont sur la
   même machine.
  </p><p>
   Pour réussir la configuration du tunnel, vous devez être autorisé pour vous
   connecter via <code class="command">ssh</code> sur <code class="literal">joe@foo.com</code>,
   comme si vous aviez tenté d'utiliser <code class="command">ssh</code> pour créer
   une session de terminal.
  </p><p>
   Vous pouvez aussi configurer la translation de port de cette façon :
</p><pre class="programlisting">
ssh -L 63333:foo.com:5432 joe@foo.com
</pre><p>
mais alors le serveur de la base de données verra la connexion venir de
son adresse liée <code class="literal">foo.com</code> qui n'est pas ouverte par son
paramétrage par défaut <code class="literal">listen_addresses =
'localhost'</code>. Ceci n'est pas habituellement ce que vous êtes.
</p><p>
Si vous devez vous connecter au serveur de bases de données via un hôte de
connexion, une configuration possible serait :
</p><pre class="programlisting">
ssh -L 63333:db.foo.com:5432 joe@shell.foo.com
</pre><p>
Notez que de cette façon la connexion de <code class="literal">shell.foo.com</code>
à <code class="literal">db.foo.com</code> ne sera pas chiffrée par le tunnel SSH.
SSH offre un certain nombre de possibilités de configuration quand le
réseau est restreint. Merci de vous référer à la documentation de SSH pour
les détails.
</p><div class="tip"><h3 class="title">Astuce</h3><p>
Plusieurs autres applications existantes peuvent fournir des tunnels
sécurisés en utilisant une procédure similaire dans le concept à celle que
nous venons de décrire.
</p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="gssapi-enc.html" title="18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.10. Connexions TCP/IP sécurisées avec le chiffrage GSSAPI</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ssh-tunnels.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="event-log-registration.html" title="18.12. Enregistrer le journal des événements sous Windows">18.12. Enregistrer le journal des événements sous Windows <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ssh-tunnels.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
