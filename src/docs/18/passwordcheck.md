---
title: "F.24. passwordcheck -- vérifier la solidité des mots de passe"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">passwordcheck  --  vérifier la solidité des mots de passe</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/passwordcheck.html">17</a> / <a href="../16/passwordcheck.html">16</a> / <a href="../15/passwordcheck.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pageinspect.html" title="F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/passwordcheck.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgbuffercache.html" title="F.25. pg_buffercache  --  inspecter l&#x27;état du cache disque de 
  PostgreSQL">F.25. pg_buffercache  --  inspecter l&#x27;état du cache disque de 
  PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.24\. passwordcheck \-\- vérifier la solidité des mots de passe { id="PASSWORDCHECK" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="passwordcheck.html#PASSWORDCHECK-CONFIGURATION-PARAMETERS">F.24.1. Paramètres de configuration</a></span></dt></dl></div><a id="id-1.11.7.35.2" class="indexterm"></a><p>
  Le module <code class="filename">passwordcheck</code> vérifie les mots de passe des
  utilisateurs quand ils sont configurés avec <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>
  ou <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a>. Si un mot de passe est considéré trop
  faible, il sera rejeté et la commande se terminera avec une erreur.
 </p><p>
  Pour activer ce module, ajoutez <code class="literal">'$libdir/passwordcheck'</code>
  dans le paramètre <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> du fichier
  <code class="filename">postgresql.conf</code>, puis redémarrez le serveur.
 </p><p>
  Vous pouvez adapter ce module à vos besoins en modifiant son code source.
  Par exemple, vous pouvez utiliser <a class="ulink" href="https://github.com/cracklib/cracklib" target="_top">CrackLib</a> pour
  vérifier les mots de passe  --  ceci requiert seulement la suppression
  des commentaires sur deux lignes du <code class="filename">Makefile</code> et la
  reconstruction du module. (Nous ne pouvons pas inclure
  <span class="productname">CrackLib</span> par défaut pour des raisons de licence.)
  Sans <span class="productname">CrackLib</span>, le module impose quelques règles
  simples sur la force du mot de passe, que vous pouvez modifier ou étendre
  au besoin.
 </p><div class="caution"><h3 class="title">Attention</h3><p>
   Pour empêcher l'envoi en clair des mots de passe sur le réseau, leur écriture
   dans les journaux applicatifs ou leur récupération par un administrateur de
   bases de données, <span class="productname">PostgreSQL</span> permet à
   l'utilisateur de fournir des mots de passe déjà chiffrés. Beaucoup de
   programmes clients utilisent cette fonctionnalité et chiffrent le mot de
   passe avant de l'envoyer au serveur.
  </p><p>
   Ceci limite l'utilité du module <code class="filename">passwordcheck</code> car,
   dans ce cas, il peut seulement tenter de deviner le mot de passe. Pour cette
   raison, <code class="filename">passwordcheck</code> n'est pas recommandé si vos
   besoins en sécurité sont importants. Il est plus intéressant d'utiliser une
   méthode d'authentification externe comme GSSAPI (voir <a class="xref" href="client-authentication.html" title="Chapitre 20. Authentification du client">Chapitre 20</a>) plutôt que de se fier aux mots de passe
   internes.
  </p><p>
   Une alternative est de modifier <code class="filename">passwordcheck</code> pour
   rejeter les mots de passe pré-chiffrés, mais forcer ainsi les utilisateurs à
   entrer leurs mots de passe en clair porte son propre lot de problèmes de
   sécurité.
  </p></div></div>

### F\.24\.1\. Paramètres de configuration { id="PASSWORDCHECK-CONFIGURATION-PARAMETERS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="varname">passwordcheck.min_password_length</code> (<code class="type">integer</code>)
     <a id="id-1.11.7.35.7.2.1.1.3" class="indexterm"></a>
    </span></dt><dd><p>
      La longueur minimale acceptable en octets d'un mot de passe. La valeur par
      défaut est 8. Seuls les superutilisateurs peuvent changer ce mot de passe.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Ce paramètre n'a pas d'effet si un utilisateur fournit un mot de passe
       déjà chiffré.
      </p></div></dd></dl></div><p>
   Dans le cas ordinaire, ce paramètre est configuré dans le fichier
   <code class="filename">postgresql.conf</code>, mais les superutilisateurs peuvent le
   modifier directement sur leurs propres sessions. Un usage typique
   serait :
  </p><pre class="programlisting">
# postgresql.conf
passwordcheck.min_password_length = 12
</pre><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pageinspect.html" title="F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/passwordcheck.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgbuffercache.html" title="F.25. pg_buffercache  --  inspecter l&#x27;état du cache disque de 
  PostgreSQL">F.25. pg_buffercache  --  inspecter l&#x27;état du cache disque de 
  PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/passwordcheck.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/passwordcheck.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
