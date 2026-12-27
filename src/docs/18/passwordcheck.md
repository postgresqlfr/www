---
title: "F.24. passwordcheck -- vérifier la solidité des mots de passe"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">passwordcheck  --  vérifier la solidité des mots de passe</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/passwordcheck.html">17</a> / <a href="../16/passwordcheck.html">16</a> / <a href="../15/passwordcheck.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pageinspect.html" title="F.23. pageinspect  --  inspection bas niveau des blocs d'une base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgbuffercache.html" title="F.25. pg_buffercache  --  inspecter l'état du cache disque de &#10;  PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.23. pageinspect  --  inspection bas niveau des blocs d'une base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> F.25. pg_buffercache  --  inspecter l'état du cache disque de 
  <span class="productname">PostgreSQL</span></td></tr></table></div></div>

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
</pre></div>
