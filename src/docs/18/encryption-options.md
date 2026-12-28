---
title: "18.8. Options de chiffrement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime.html">Configuration du serveur et mise en place</a></span> » <span class="breadcrumb-node">Options de chiffrement</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/encryption-options.html">17</a> / <a href="../16/encryption-options.html">16</a> / <a href="../15/encryption-options.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="preventing-server-spoofing.html" title="18.7. Empêcher l&#x27;usurpation de serveur (spoofing)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.7. Empêcher l&#x27;usurpation de serveur (spoofing)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/encryption-options.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ssl-tcp.html" title="18.9. Connexions TCP/IP sécurisées avec SSL">18.9. Connexions TCP/IP sécurisées avec SSL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 18\.8\. Options de chiffrement { id="ENCRYPTION-OPTIONS" }

<div class="pgContent"><a id="id-1.6.5.11.2" class="indexterm"></a><p>
<span class="productname">PostgreSQL</span> offre du chiffrement à différents niveaux
et offre une certaine flexibilité pour éviter que les données soient révélées
à cause d'un vol du serveur de la base de données, d'administrateurs peu scrupuleux
et de réseaux non sécurisés. Le chiffrement pourrait aussi être requis pour
sécuriser des données sensibles, par exemple des informations médicales ou des
transactions financières.
</p><div class="variablelist"><dl class="variablelist"><dt><span class="term">Chiffrement du mot de passe</span></dt><dd><p>
Les mots de passe des utilisateurs de la base de données sont stockées
suivant des hachages (déterminés par la configuration du paramètre <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a>), donc l'administrateur ne peut pas
déterminer le mot de passe actuellement affecté à l'utilisateur. Si le
chiffrage MD5 ou SCRAM est utilisé pour l'authentification du client, le mot
de passe non chiffré n'est jamais, y compris temporairement, présent sur le
serveur parce que le client le chiffre avant de l'envoyer sur le réseau.
SCRAM est à préférer parce qu'il s'agit d'un standard Internet et qu'il
est bien plus sécurisé que le protocole d'authentification MD5 spécifique à
PostgreSQL.
</p><div class="warning"><h3 class="title">Avertissement</h3><p>
      Le support de mots de passe chiffrés en MD5 est abandonné et sera supprimé
      dans une prochaine version de <span class="productname">PostgreSQL</span>.
      Référez-vous à <a class="xref" href="auth-password.html" title="20.5. Authentification par mot de passe">Section 20.5</a> pour des détails pour migrer
      sur d'autres types de méthode.
     </p></div></dd><dt><span class="term">chiffrement de colonnes spécifiques</span></dt><dd><p>
Le module <a class="xref" href="pgcrypto.html" title="F.26. pgcrypto -- fonctions de chiffrement">pgcrypto</a> autorise le stockage chiffré de certains
champs. Ceci est utile si seulement certaines données sont sensibles.
Le client fournit la clé, la donnée est déchiffrée sur
le serveur puis envoyée au client.
</p><p>
La donnée déchiffrée et la clé de déchiffrement sont présentes sur le serveur
pendant un bref moment où la donnée est déchiffrée, puis envoyée entre le
client et le serveur. Il y a donc un bref moment où la donnée et les
clés peuvent être interceptées par quelqu'un ayant un accès complet au
serveur de bases de données, tel que l'administrateur du système.
</p></dd><dt><span class="term">chiffrement de la partition de données</span></dt><dd><p>
Le chiffrement du stockage peut se réaliser au niveau du système de
fichiers ou au niveau du bloc. Les options de chiffrement des systèmes
de fichiers sous Linux incluent eCryptfs et EncFS, alors que FreeBSD
utilise PEFS. Les options de chiffrement au niveau bloc ou au niveau
disque incluent dm-crypt + LUKS sur Linux et les modules GEOM geli et
gbde sur FreeBSD. Beaucoup d'autres systèmes d'exploitation supportent
cette fonctionnalité, y compris Windows.
</p><p>
Ce mécanisme empêche les données non chiffrées d'être lues à partir des
lecteurs s'ils sont volés. Ceci ne protège pas contre les attaques quand
le système de fichiers est monté parce que, une fois monté, le système
d'exploitation fournit une vue non chiffrée des données. Néanmoins, pour
monter le système de fichiers, vous avez besoin d'un moyen pour fournir
la clé de chiffrement au système d'exploitation et, quelquefois, la clé
est stocké quelque part près de l'hôte qui monte le disque.
</p></dd><dt><span class="term">chiffrement des données sur le réseau</span></dt><dd><p>
Les connexions SSL chiffrent toutes les données envoyées sur le
réseau : le mot de passe, les requêtes et les données renvoyées. Le
fichier <code class="filename">pg_hba.conf</code> permet aux administrateurs de spécifier
quels hôtes peuvent utiliser des connexions non chiffrées (<code class="literal">host</code>)
et lesquels requièrent des connexions SSL (<code class="literal">hostssl</code>). De plus,
les clients peuvent spécifier qu'ils se connectent aux serveurs seulement
via SSL.
</p><p>
Les connexions chiffrées par GSSAPI chiffrent toutes les données
envoyées sur le réseau, dont les requêtes et les données renvoyées.
(Aucun mot de passe n'est envoyé sur le réseau).
Le fichier <code class="filename">pg_hba.conf</code> permet aux administrateurs
d'indiquer quels clients peuvent utiliser des connexions non chiffrées
(<code class="literal">host</code>) et lesquels nécessitent des connexions
chiffrées par GSSAPI (<code class="literal">hostgssenc</code>).
Les clients peuvent aussi préciser qu'ils ne se connecteront
qu'avec des connexions chiffrées par GSSAPI
(<code class="literal">gssencmode=require</code>).

</p><p>
<span class="application">Stunnel</span> ou
<span class="application">SSH</span> peuvent aussi
être utilisés pour chiffrer les transmissions.
</p></dd><dt><span class="term">Authentification de l'hôte SSL</span></dt><dd><p>
Il est possible que le client et le serveur fournissent des certificats
SSL à l'autre. Cela demande une configuration supplémentaire
de chaque côté mais cela fournit une vérification plus forte de l'identité
que la simple utilisation de mots de passe. Cela empêche un ordinateur de
se faire passer pour le serveur assez longtemps pour lire le mot de passe
envoyé par le client. Cela empêche aussi les attaques du type <span class="quote">« <span class="quote">man
in the middle</span> »</span> où un ordinateur, entre le client et le serveur,
prétend être le serveur, lit et envoie les données entre le client et le
serveur.
</p></dd><dt><span class="term">Chiffrement côté client</span></dt><dd><p>
Si vous n'avez pas confiance en l'administrateur système du serveur, il
est nécessaire
que le client crypte les données ; de cette façon, les données non
cryptées n'apparaissent jamais sur le serveur de la base de données. Les
données sont cryptées sur le client avant d'être envoyé au serveur, et les
résultats de la base de données doivent être décryptés sur le client avant
d'être utilisés.
</p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="preventing-server-spoofing.html" title="18.7. Empêcher l&#x27;usurpation de serveur (spoofing)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 18.7. Empêcher l&#x27;usurpation de serveur (spoofing)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime.html" title="Chapitre 18. Configuration du serveur et mise en place"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/encryption-options.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ssl-tcp.html" title="18.9. Connexions TCP/IP sécurisées avec SSL">18.9. Connexions TCP/IP sécurisées avec SSL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/encryption-options.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/runtime.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
