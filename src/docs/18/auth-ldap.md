---
title: "20.10. Authentification LDAP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification LDAP</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/auth-ldap.html">17</a> / <a href="../16/auth-ldap.html">16</a> / <a href="../15/auth-ldap.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="auth-peer.html" title="20.9. Authentification Peer"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.9. Authentification Peer</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-ldap.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-radius.html" title="20.11. Authentification RADIUS">20.11. Authentification RADIUS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 20\.10\. Authentification LDAP { id="AUTH-LDAP" }

<div class="pgContent"><a id="id-1.6.7.17.2" class="indexterm"></a><p>
   Ce mécanisme d'authentification opère de façon similaire à
   <code class="literal">password</code> à ceci près qu'il utilise LDAP comme
   méthode de vérification des mots de passe.
   LDAP n'est utilisé que pour valider les paires
   nom d'utilisateur/mot de passe. De ce fait, pour pouvoir utiliser LDAP
   comme méthode d'authentification, l'utilisateur doit préalablement exister
   dans la base.
  </p><p>
   L'authentification LDAP peut opérer en deux modes. Dans le premier mode,
   que nous appellerons le mode « simple bind », le serveur fera un « bind »
   sur le nom distingué comme <em class="replaceable"><code>préfixe</code></em>
   <em class="replaceable"><code>nom_utilisateur</code></em> <em class="replaceable"><code>suffixe</code></em>.
   Typiquement, le paramètre <em class="replaceable"><code>prefix</code></em> est utilisé pour spécifier
   <code class="literal">cn=</code> ou <em class="replaceable"><code>DOMAIN</code></em><code class="literal">\</code> dans un
   environnement Active Directory. <em class="replaceable"><code>suffix</code></em> est utilisé pour spécifier le reste
   du DN dans un environnement autre qu'Active Directory.
  </p><p>
   Dans le second mode, que nous appellerons mode « search+bind »,
   le serveur commence un « bind » sur le répertoire
   LDAP avec un nom d'utilisateur et un mot de passe fixés, qu'il indique à
   <em class="replaceable"><code>ldapbinddn</code></em> et
   <em class="replaceable"><code>ldapbindpasswd</code></em>. Il réalise une recherche de
   l'utilisateur en essayant de se connecter à la base de données. Si aucun
   utilisateur et aucun mot de passe n'est configuré, un « bind » anonyme
   sera tenté sur le répertoire. La recherche sera réalisée sur le sous-arbre
   sur <em class="replaceable"><code>ldapbasedn</code></em>, et essaiera une correspondance
   exacte de l'attribut indiqué par
   <em class="replaceable"><code>ldapsearchattribute</code></em>. Une fois que
   l'utilisateur a été trouvé lors de cette recherche, le serveur
   effectue un nouveau « bind » au répertoire en tant que
   cet utilisateur, en utilisant le mot de passe indiqué par le client pour
   vérifier que la chaîne de connexion est correcte. Ce mode est identique à
   celui utilisé par les schémas d'authentification LDAP dans les autres
   logiciels, tels que les modules Apache <code class="literal">mod_authnz_ldap</code>
   et <code class="literal">pam_ldap</code>. Cette méthode permet une plus grande
   flexibilité sur l'emplacement des objets utilisateurs dans le répertoire
   mais causera deux requêtes supplémentaires au serveur LDAP.
  </p><p>
   Les options de configuration suivantes sont utilisées dans les deux modes :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ldapserver</code></span></dt><dd><p>
       Noms ou adresses IP des serveurs LDAP auxquels se connecter.
       Plusieurs serveurs peuvent être indiqués, en les séparant par
       des espaces.
      </p></dd><dt><span class="term"><code class="literal">ldapport</code></span></dt><dd><p>
       Numéro de port du serveur LDAP auquel se connecter. Si aucun port
       n'est spécifié, le port par défaut de la bibliothèque LDAP sera utilisé.
      </p></dd><dt><span class="term"><code class="literal">ldapscheme</code></span></dt><dd><p>
       Positionner à <code class="literal">ldaps</code> pour utiliser LDAPS.  Il s'agit
       d'une utilisation non standard de LDAP sur SSL, supportée par certaines
       implémentations de serveurs LDAP.  Voir aussi l'option
       <code class="literal">ldaptls</code> pour une méthode alternative.
      </p></dd><dt><span class="term"><code class="literal">ldaptls</code></span></dt><dd><p>
       Positionnez à 1 pour que la connexion entre PostgreSQL et le serveur
       LDAP utilise du chiffrage TLS. Ceci utilise l'opération <code class="literal">StartTLS</code>
       d'après la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc4513" target="_top">RFC 4513</a>.
       Voir aussi l'option <code class="literal">ldapscheme</code>
       pour une alternative.
      </p></dd></dl></div><p>
  </p><p>
   Veuillez noter que l'utilisation de <code class="literal">ldapscheme</code> ou de
   <code class="literal">ldaptls</code> ne chiffre que le trafic entre le serveur
   PostgreSQL et le serveur LDAP. La connexion entre le serveur PostgreSQL et
   le client PostgreSQL ne sera pas pour autant chiffée, à moins que SSL ne
   soit également utilisé pour la connexion.
  </p><p>
   Les options suivantes sont utilisées uniquement dans le mode « simple
   bind » :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ldapprefix</code></span></dt><dd><p>
       Chaîne à préfixer au nom de l'utilisateur pour former le DN utilisé
       comme lien lors d'une simple authentification
       <span class="foreignphrase"><em class="foreignphrase">bind</em></span>.
      </p></dd><dt><span class="term"><code class="literal">ldapsuffix</code></span></dt><dd><p>
       Chaîne à suffixer au nom de l'utilisateur pour former le DN utilisé
       comme lien lors d'une simple authentification
       <span class="foreignphrase"><em class="foreignphrase">bind</em></span>.
      </p></dd></dl></div><p>
  </p><p>
   Les options suivantes sont utilisées uniquement dans le mode «
   search+bind » :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ldapbasedn</code></span></dt><dd><p>
       Racine DN pour commencer la recherche de l'utilisateur lors d'une
       authentification <span class="foreignphrase"><em class="foreignphrase">search+bind</em></span>.
      </p></dd><dt><span class="term"><code class="literal">ldapbinddn</code></span></dt><dd><p>
       DN de l'utilisateur pour se lier au répertoire avec lequel effectuer
       la recherche lors d'une authentification
       <span class="foreignphrase"><em class="foreignphrase">search+bind</em></span>.
      </p></dd><dt><span class="term"><code class="literal">ldapbindpasswd</code></span></dt><dd><p>
       Mot de passe de l'utilisateur pour se lier au répertoire avec lequel
       effectuer la recherche lors d'une authentification
       <span class="foreignphrase"><em class="foreignphrase">search+bind</em></span>.
      </p></dd><dt><span class="term"><code class="literal">ldapsearchattribute</code></span></dt><dd><p>
       Attribut à faire correspondre au nom d'utilisateur dans la recherche
       lors d'une authentification <span class="foreignphrase"><em class="foreignphrase">search+bind</em></span>.
       Si aucun attribut n'est indiqué, l'attribut <code class="literal">uid</code>
       sera utilisé.
      </p></dd><dt><span class="term"><code class="literal">ldapsearchfilter</code></span></dt><dd><p>
       Le filtre de recherche à utiliser lors d'une authentification
       search+bind.  Toutes les occurrences de <code class="literal">$username</code>
       seront remplacées par le nom d'utilisateur.  Cela permet des filtres de
       recherche plus flexibles que <code class="literal">ldapsearchattribute</code>.
      </p></dd></dl></div><p>
  </p><p>
   L'option suivante peut être utilisée comme une autre manière d'écrire certaines
   options LDPH ci-dessus, de façon plus compacte et conforme aux standards.
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ldapurl</code></span></dt><dd><p>
       Une URL LDAP dont le format est spécifié par la <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc4516" target="_top">RFC 4516</a>.
       Le format est :
       </p><pre class="synopsis">
ldap[s]://<em class="replaceable"><code>hote</code></em>[:<em class="replaceable"><code>port</code></em>]/<em class="replaceable"><code>basedn</code></em>[?[<em class="replaceable"><code>attribut</code></em>][?[<em class="replaceable"><code>scope</code></em>][?[<em class="replaceable"><code>filtre</code></em>]]]]
       </pre><p>
       <em class="replaceable"><code>scope</code></em> doit faire partie des possibilités
       suivantes : <code class="literal">base</code>, <code class="literal">one</code>,
       <code class="literal">sub</code>. Ce sera généralement la dernière possibilité.
       (La valeur par défaut est <code class="literal">base</code>, qui n'est
       généralement pas utile dans ce cadre là.)
       <em class="replaceable"><code>attribute</code></em> peut désigner un unique attribut,
       auquel cas il sera utilisé comme valeur pour
       <code class="literal">ldapsearchattribute</code>.  Si
       <em class="replaceable"><code>attribute</code></em> est vide, alors
       <em class="replaceable"><code>filter</code></em> peut être utilisé comme valeur pour
       <code class="literal">ldapsearchfilter</code>.
      </p><p>
       Le schéma d'URL <code class="literal">ldaps</code> choisit la méthode LDAPS pour
       établir une connexion LDAP sur SSL, qui est équivalent à l'utilisation
       de <code class="literal">ldapscheme=ldaps</code>.  Pour utiliser une connexion
       LDAP chiffrée en utilisant l'opération <code class="literal">StartTLS</code>,
       utilisez le schéma d'URL normal <code class="literal">ldap</code> et spécifiez
       l'option <code class="literal">ldaptls</code> en plus de
       <code class="literal">ldapurl</code>.
      </p><p>
       Pour les « bind » non anonymes, <code class="literal">ldapbinddn</code> et
       <code class="literal">ldapbindpasswd</code> doivent être spécifiées comme des
       options séparées.
      </p><p>
       Les URL LDAP sont actuellement seulement supportées par
       <span class="productname">OpenLDAP</span>, et pas sous Windows.
      </p></dd></dl></div><p>
  </p><p>
   Mixer les options de configurations du mode « simple bind » et du mode
   « search+bind » est une erreur.
   Pour utiliser <code class="literal">ldapurl</code> en mode simple bind, l'URL ne
   doit contenir ni <code class="literal">basedn</code> ni d'éléments de requête.
  </p><p>
   Lorsque vous utilisez le mode search+bind mode, la recherche peut être
   effectuée en utilisant l'attribut unique spécifié avec
   <code class="literal">ldapsearchattribute</code>, ou en utilisant un filtre de
   recherche personnalisé avec <code class="literal">ldapsearchfilter</code>.
   Spécifier <code class="literal">ldapsearchattribute=foo</code> est équivalent à
   spécifier <code class="literal">ldapsearchfilter="(foo=$username)"</code>.  Si aucune
   de ces options n'est spécifiée, le comportement par défaut est
   <code class="literal">ldapsearchattribute=uid</code>.
  </p><p>
   Si <span class="productname">PostgreSQL</span> a été compilé avec
   <span class="productname">OpenLDAP</span> comme bibliothèque LDAP cliente,
   l'option de configuration <code class="literal">ldapserver</code> peut être omise.
   Dans ce cas, une liste de noms d'hôtes et ports sera recherchée via les
   enregistrements <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc2782" target="_top">RFC
   2782</a> DNS SRV. Le nom
   <code class="literal">_ldap._tcp.DOMAIN</code> est recherché, où
   <code class="literal">DOMAIN</code> est extrait de <code class="literal">ldapbasedn</code>.
  </p><p>
   Voici un exemple de configuration LDAP pour le mode « simple bind » :
   </p><pre class="programlisting">
host ... ldap ldapserver=ldap.example.net ldapprefix="cn=" ldapsuffix=", dc=example, dc=net"
   </pre><p>
   Quand une connexion au serveur de base de données est demandée en tant que
   <code class="literal">un_utilisateur</code>, PostgreSQL tentera un « bind » vers le
   serveur LDAP en utilisant le DN <code class="literal">cn=un_utilisateur, dc=example,
    dc=net</code> et le mot de passe fourni par le client. Si cette connexion
   réussit, l'accès à la base de données est accepté.
  </p><p>
   Voici une configuration simple-bind différente, qui utilise le schéma LDAPS
   et un port personnalisé, écrite sous forme d'URL :
</p><pre class="programlisting">
host ... ldap ldapurl="ldaps://ldap.example.net:49151" ldapprefix="cn=" ldapsuffix=", dc=example, dc=net"
</pre><p>
   Cette syntaxe est légèrement plus compacte que de spécifier <code class="literal">ldapserver</code>,
   <code class="literal">ldapscheme</code>, et <code class="literal">ldapport</code> séparément.
  </p><p>
   Voici un exemple de configuration LDAP pour le mode « search+bind » :
   </p><pre class="programlisting">
host ... ldap ldapserver=ldap.example.net ldapbasedn="dc=example, dc=net" ldapsearchattribute=uid
   </pre><p>
   Quand une connexion au serveur de base de données est tentée en tant que
   <code class="literal">un_utilisateur</code>, PostgreSQL tentera un « bind » anonyme
   (car <code class="literal">ldapbinddn</code> n'a pas été précisé) au serveur LDAP,
   effectuera une recherche pour <code class="literal">(uid=un_utilisateur)</code> sous
   le DN de base spécifié. Si une entrée est trouvée, il tentera alors de faire un
   « bind » en utilisant l'information trouvée et le mot de passe fourni par le
   client. Si ce deuxième « bind » réussit, l'accès à la base est autorisé.
  </p><p>
   Voici la même configuration « search+bind » écrite sous la forme d'une
   URL :
   </p><pre class="programlisting">
host ... ldap ldapurl="ldap://ldap.example.net/dc=example,dc=net?uid?sub"
   </pre><p>
   D'autres logiciels qui supportent l'authentification LDAP utilisent le
   même format d'URL donc cela facilitera le partage de configuration.
  </p><p>
   Voici un exemple de configuration search+bind configuration qui utilise
   <code class="literal">ldapsearchfilter</code> plutôt que
   <code class="literal">ldapsearchattribute</code> pour permettre l'authentification
   par nom d'utilisateur ou adresse mail :
   </p><pre class="programlisting">
host ... ldap ldapserver=ldap.example.net ldapbasedn="dc=example, dc=net" ldapsearchfilter="(|(uid=$username)(mail=$username))"
   </pre><p>
  </p><p>
   Voici un exemple de configuration search+bind qui utilise la découverte DNS
   SRV pour trouver le(s) nom(s) d'hôte et port(s) pour le service LDAP pour
   le nom de domaine <code class="literal">example.net</code> :
   </p><pre class="programlisting">
host ... ldap ldapbasedn="dc=example,dc=net"
   </pre><p>
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Comme LDAP utilise souvent des virgules et des espaces pour séparer
    les différentes parties d'un DN, il est souvent nécessaire d'utiliser
    des paramètres entourés de guillemets durant le paramétrage des options
    LDAP, comme montré dans les exemples.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="auth-peer.html" title="20.9. Authentification Peer"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 20.9. Authentification Peer</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="client-authentication.html" title="Chapitre 20. Authentification du client"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/auth-ldap.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="auth-radius.html" title="20.11. Authentification RADIUS">20.11. Authentification RADIUS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/auth-ldap.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/client-auth.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
