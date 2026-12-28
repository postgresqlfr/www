---
title: "20.2. Emplacement des fichiers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Emplacement des fichiers</span><div class="supported-versions">Supported Versions: <a href="../18/runtime-config-file-locations.html">18</a> / <a href="../17/runtime-config-file-locations.html">17</a> / <strong>16</strong> / <a href="../15/runtime-config-file-locations.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="config-setting.html" title="20.1. Paramètres de configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.1. Paramètres de configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/runtime-config-file-locations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-connection.html" title="20.3. Connexions et authentification">20.3. Connexions et authentification <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.2\. Emplacement des fichiers { id="RUNTIME-CONFIG-FILE-LOCATIONS" }

<div class="pgContent"><p>
 En plus du fichier <code class="filename">postgresql.conf</code> déjà mentionné,
 <span class="productname">PostgreSQL</span> utilise deux autres fichiers de
 configuration éditables manuellement. Ces fichiers contrôlent
 l'authentification du client (leur utilisation est discutée dans le
 <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a>). Par défaut, les trois fichiers de
 configuration sont stockés dans le répertoire data du cluster de bases
 de données. Les paramètres décrits dans cette section permettent de
 déplacer les fichiers de configuration. Ce qui peut en faciliter
 l'administration. Il est, en particulier, souvent plus facile de
 s'assurer que les fichiers de configuration sont correctement sauvegardés
 quand ils sont conservés à part.
</p><div class="variablelist"><dl class="variablelist"><dt id="GUC-DATA-DIRECTORY"><span class="term"><code class="varname">data_directory</code> (<code class="type">string</code>)</span> <a href="#GUC-DATA-DIRECTORY" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.1.2.1" class="indexterm"></a><p>
    Indique le répertoire à utiliser pour le stockage des données.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-CONFIG-FILE"><span class="term"><code class="varname">config_file</code> (<code class="type">string</code>)</span> <a href="#GUC-CONFIG-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.2.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration principal du serveur
    (appelé <code class="filename">postgresql.conf</code>). Ce paramètre
    ne peut être initialisé que sur la ligne de commande de
    <code class="command">postgres</code>.
   </p></dd><dt id="GUC-HBA-FILE"><span class="term"><code class="varname">hba_file</code> (<code class="type">string</code>)</span> <a href="#GUC-HBA-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.3.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration de l'authentification
    fondée sur l'hôte (appelé <code class="filename">pg_hba.conf</code>).
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-IDENT-FILE"><span class="term"><code class="varname">ident_file</code> (<code class="type">string</code>)</span> <a href="#GUC-IDENT-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.4.2.1" class="indexterm"></a><p>
    Indique le fichier de configuration pour la correspondance des
    noms d'utilisateurs, fichier appelé
    <code class="filename">pg_ident.conf</code>). Voir <a class="xref" href="auth-username-maps.html" title="21.2. Correspondances d'utilisateurs">Section 21.2</a> pour plus de détails.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd><dt id="GUC-EXTERNAL-PID-FILE"><span class="term"><code class="varname">external_pid_file</code> (<code class="type">string</code>)</span> <a href="#GUC-EXTERNAL-PID-FILE" class="id_link">#</a></dt><dd><a id="id-1.6.7.5.3.5.2.1" class="indexterm"></a><p>
    Indique le nom d'un fichier supplémentaire d'identifiant de
    processus (PID) créé par le serveur à l'intention des
    programmes d'administration du serveur.
    Ce paramètre ne peut être initialisé qu'au lancement du
    serveur.
   </p></dd></dl></div><p>
 Dans une installation par défaut, aucun des paramètres ci-dessus n'est
 configuré explicitement. À la place, le répertoire des données est
 indiqué par l'option <code class="option">-D</code> en ligne de commande ou par
 la variable d'environnement <code class="envar">PGDATA</code>. Les fichiers de
 configuration sont alors tous disponibles dans le répertoire des données.
</p><p>
 Pour conserver les fichiers de configuration dans un répertoire
 différent de data, l'option <code class="option">-D</code> de la ligne de
 commande <code class="command">postgres</code>
 ou la variable d'environnement <code class="envar">PGDATA</code> doit pointer sur le
 répertoire contenant les fichiers de configuration. Le paramètre
 <code class="varname">data_directory</code> doit alors être configuré dans le
 fichier <code class="filename">postgresql.conf</code> (ou sur la ligne de commande) pour
 préciser où est réellement situé le répertoire des données.
 <code class="varname">data_directory</code> surcharge <code class="option">-D</code> et
 <code class="envar">PGDATA</code> pour l'emplacement du répertoire des données,
 mais pas pour l'emplacement des fichiers de configuration.
</p><p>
 les noms des fichiers de configuration et leur emplacement peuvent
 être indiqués individuellement en utilisant les
 paramètres <code class="varname">config_file</code>, <code class="varname">hba_file</code> et/ou
 <code class="varname">ident_file</code>. <code class="varname">config_file</code> ne peut être
 indiqué que sur la ligne de commande de <code class="command">postgres</code>
 mais les autres peuvent être placés dans le fichier de configuration
 principal. Si les trois paramètres et <code class="varname">data_directory</code> sont
 configurés explicitement, alors il n'est pas nécessaire d'indiquer
 <code class="option">-D</code> ou <code class="envar">PGDATA</code>.
</p><p>
 Lors de la configuration de ces paramètres, un chemin relatif est
 interprété d'après le répertoire d'où est lancé <code class="command">postgres</code>.
</p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="config-setting.html" title="20.1. Paramètres de configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.1. Paramètres de configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="runtime-config.html" title="Chapitre 20. Configuration du serveur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/runtime-config-file-locations.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="runtime-config-connection.html" title="20.3. Connexions et authentification">20.3. Connexions et authentification <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/runtime-config-file-locations.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/config.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
