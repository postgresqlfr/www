<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.2. Correspondances d'utilisateurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf" /><link rel="next" href="auth-methods.html" title="21.3. Méthodes d'authentification" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Correspondances d'utilisateurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="auth-methods.html" title="21.3. Méthodes d'authentification">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.1. Le fichier <code class="filename">pg_hba.conf</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.3. Méthodes d'authentification</td></tr></table></div><div class="sect1" id="AUTH-USERNAME-MAPS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.2. Correspondances d'utilisateurs <a href="#AUTH-USERNAME-MAPS" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.9.2" class="indexterm"></a><p>
   Lorsqu'on utilise une authentification externe telle que Ident ou GSSAPI,
   le nom de l'utilisateur du système d'exploitation qui a initié la connexion
   peut ne pas être le même que celui de l'utilisateur de la base à laquelle il
   tente de se connecter. Dans ce cas, une table de correspondance d'identités
   peut être mise en place pour faire correspondre le nom d'utilisateur système
   au nom d'utilisateur base de donnée. Pour utiliser une table de correspondance
   d'identités, spécifiez <code class="literal">map</code>=<em class="replaceable"><code>nom-table</code></em>
   dans le champ options de <code class="filename">pg_hba.conf</code>. Cette option est supportée
   pour toutes les méthodes d'authentification qui reçoivent des noms d'utilisateurs
   externes. Comme différentes correspondances peuvent être nécessaires pour différentes
   connexions, le nom de la table à utiliser doit être spécifié dans le paramètre
   <em class="replaceable"><code>nom-table</code></em> de <code class="filename">pg_hba.conf</code> afin
   d'indiquer quelle table utiliser pour chaque connexion.
  </p><p>
   Les tables de correspondance de noms d'utilisateurs sont définies dans le fichier de
   correspondance, qui par défaut s'appelle
   <code class="filename">pg_ident.conf</code><a id="id-1.6.8.9.4.2" class="indexterm"></a>
   et est stocké dans le répertoire de données du cluster. (Toutefois, il est
   possible de placer la table de correspondance ailleurs ; voir le
   paramètre de configuration <a class="xref" href="runtime-config-file-locations.html#GUC-IDENT-FILE">ident_file</a>.)
   Le fichier de table de correspondance contient des lignes de la forme
   suivante :
</p><pre class="synopsis">
<em class="replaceable"><code>nom-table</code></em> <em class="replaceable"><code>nom-d-utilisateur-systeme</code></em> <em class="replaceable"><code>nom-d-utilisateur-base</code></em>
<em class="replaceable"><code>include</code></em> <em class="replaceable"><code>fichier</code></em>
<em class="replaceable"><code>include_if_exists</code></em> <em class="replaceable"><code>fichier</code></em>
<em class="replaceable"><code>include_dir</code></em> <em class="replaceable"><code>répertoire</code></em>
   </pre><p>
   Les commentaires, les blancs et les continuations de ligne sont traités
   de la même façon que dans
   <code class="filename">pg_hba.conf</code>. Le <em class="replaceable"><code>nom-table</code></em>
   est un nom arbitraire qui sera utilisé pour faire référence à cette table
   de correspondance dans <code class="filename">pg_hba.conf</code>. Les deux autres
   champs spécifient un nom d'utilisateur du système d'exploitation et un nom
   d'utilisateur de la base de données correspondant. Le même
   <em class="replaceable"><code>nom-correspondance</code></em> peut être utilisé de façon
   répétée pour indiquer plusieurs correspondances d'utilisateur dans la
   même carte.
  </p><p>
   Comme pour <code class="filename">pg_hba.conf</code>, les lignes dans ce fichier
   peuvent inclure des directives, en suivant les mêmes règles.
  </p><p>
   Il n'y a aucune restriction sur le nombre d'utilisateurs de base de données
   auxquels un utilisateur du système d'exploitation peut correspondre et
   vice-versa. Du coup, les entrées dans une carte signifient que
   <span class="quote">« <span class="quote">cet utilisateur du système d'exploitation est autorisé à se connecter
   en tant que cet utilisateur de la base de données</span> »</span>, plutôt que
   supposer qu'ils sont équivalents. La connexion sera autorisée s'il existe
   une entrée dans la carte qui correspond au nom d'utilisateur obtenu à partir
   du système d'authentification externe pour le nom de l'utilisateur de la base
   de données que l'utilisateur a indiqué. La valeur <code class="literal">all</code>
   peut être utilisé comme <em class="replaceable"><code>database-username</code></em>
   pour indiquer que, si <em class="replaceable"><code>system-username</code></em>
   correspond, alors cet utilisateur est autorisé à se connecter en tant
   que n'importe quel utilisateur de base existant. Ajouter des guillemets à
   <code class="literal">all</code> lui fait perdre sa signification spéciale.
  </p><p>
   Si le champ <em class="replaceable"><code>database-username</code></em> commence avec un caractère <code class="literal">+</code>, alors l'utilisateur du système d'exploitation
   peut se connecter en tant que n'importe quel utilisateur appartenant à ce
   rôle, de façon similaire à la façon dont sont traités les noms d'utilisateur
   commençant par <code class="literal">+</code> dans <code class="literal">pg_hba.conf</code>.
   De ce fait, une symbole <code class="literal">+</code> signifie <span class="quote">« <span class="quote">correspond à tout
   rôle membre direct ou indirect de ce rôle</span> »</span>, alors qu'un nom sans
   <code class="literal">+</code> correspond uniquement à ce rôle spécifique. Mettre
   entre guillemet un nom de rôle commençant par <code class="literal">+</code> fait perdre
   au <code class="literal">+</code> sa signification spéciale.
  </p><p>
   Si le champ <em class="replaceable"><code>system-username</code></em> commence avec un
   slash (<code class="literal">/</code>), le reste du champ est traité comme une
   expression rationnelle. (Voir <a class="xref" href="functions-matching.html#POSIX-SYNTAX-DETAILS" title="9.7.3.1. Détails sur les expressions rationnelles">Section 9.7.3.1</a> pour les
   détails de la syntaxe des expressions rationnelles avec
   <span class="productname">PostgreSQL</span>.). L'expression rationnelle peut
   inclure une copie simple ou une sous-expression entre parenthèses. La
   portion du nom d'utilisateur système
   qui correspond à la copie peut ensuite être référencée dans
   le champ <em class="replaceable"><code>database-username</code></em> avec le joker
   <code class="literal">\1</code> (antislash-un). Ceci permet la correspondance de
   plusieurs noms d'utilisateurs sur une seule ligne, ce qui est particulièrement
   utile pour les substitutions simples. Par exemple, ces entrées
   </p><pre class="programlisting">
mymap   /^(.*)@mydomain\.com$      \1
mymap   /^(.*)@otherdomain\.com$   guest
   </pre><p>
   supprimeront la partie domaine pour les utilisateurs de système d'exploitation
   dont le nom finissent avec <code class="literal">@mydomain.com</code>, et permettront aux
   utilisateurs dont le nom se termine avec <code class="literal">@otherdomain.com</code> de
   se connecter en tant que <code class="literal">guest</code>.
   Mettre entre guillemets un <em class="replaceable"><code>database-username</code></em>
   contenant <code class="literal">\1</code> <span class="emphasis"><em>ne fait pas</em></span> perdre sa
   signification spéciale à <code class="literal">\1</code>.
  </p><p>
   Si le champ <em class="replaceable"><code>database-username</code></em> commence avec un
   slash (<code class="literal">/</code>), le reste du champ est traité comme une
   expression rationnelle.
   Quand le champ <em class="replaceable"><code>database-username</code></em> est une
   expression rationnelle, il n'est pas possible d'utiliser
   <code class="literal">\1</code> à l'intérieur pour faire référence à une copie du
   champ <em class="replaceable"><code>system-username</code></em>.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Gardez en tête que, par défaut, une expression rationnelle peut correspondre
    à une petite partie d'une chaîne. Il est généralement conseillé d'utiliser
    les jokers <code class="literal">^</code> et <code class="literal">$</code>, comme indiqué dans
    l'exemple ci-dessus, pour forcer une correspondance sur le nom entier de
    l'utilisateur du système d'exploitation.
   </p></div><p>
   Le fichier <code class="filename">pg_ident.conf</code> est lu au démarrage et
   quand le processus principal du serveur reçoit un signal
   <span class="systemitem">SIGHUP</span><a id="id-1.6.8.9.11.3" class="indexterm"></a>.
   Si vous éditez le fichier sur un système en cours d'utilisation, vous devez
   notifier le postmaster (en utilisant<code class="literal">pg_ctl reload</code>, en
   appelant la fonction SQL <code class="function">pg_reload_conf()</code>, ou
   <code class="literal">kill -HUP</code>) pour lui faire relire le fichier.
  </p><p>
   La vue système <a class="link" href="view-pg-ident-file-mappings.html" title="54.10. pg_ident_file_mappings"><code class="structname">pg_ident_file_mappings</code></a>
   peut être utile pour tester des modifications du fichier
   <code class="filename">pg_ident.conf</code> et pour diagnostiquer des problèmes si le
   chargement du fichier n'a pas eu les effets désirés. Les lignes de la vue
   avec le champ <code class="structfield">error</code> non NULL indiquent des
   problèmes dans les lignes correspondantes du fichier.
  </p><p>
   Un fichier <code class="filename">pg_ident.conf</code> qui pourrait être utilisé
   avec le fichier <code class="filename">pg_hba.conf</code> de
   <a class="xref" href="auth-pg-hba-conf.html#EXAMPLE-PG-HBA.CONF" title="Exemple 21.1. Exemple d'entrées de pg_hba.conf">Exemple 21.1</a> est montré en
   <a class="xref" href="auth-username-maps.html#EXAMPLE-PG-IDENT.CONF" title="Exemple 21.2. Un exemple de fichier pg_ident.conf">Exemple 21.2</a>. Dans cet exemple,
   toute personne connectée sur une machine du réseau 192.168 qui n'a pas
   le nom d'utilisateur du système d'exploitation <code class="literal">bryanh</code>, <code class="literal">ann</code>,
   ou <code class="literal">robert</code> verrait son accès refusé. L'utilisateur Unix
   <code class="literal">robert</code> ne verrait son accès autorisé que lorsqu'il essaie
   de se connecter en tant qu'utilisateur <span class="productname">PostgreSQL</span>
   <code class="literal">bob</code>, pas en tant que <code class="literal">robert</code> ou
   qui que ce soit d'autre. <code class="literal">ann</code> ne serait autorisée à se connecter
   qu'en tant que <code class="literal">ann</code>. L'utilisateur <code class="literal">bryanh</code>
   aurait le droit de se connecter soit en tant que <code class="literal">bryanh</code>,
   soit en tant que <code class="literal">guest1</code>.
  </p><div class="example" id="EXAMPLE-PG-IDENT.CONF"><p class="title"><strong>Exemple 21.2. Un exemple de fichier <code class="filename">pg_ident.conf</code></strong></p><div class="example-contents"><pre class="programlisting">
# MAPNAME     SYSTEM-USERNAME   PG-USERNAME

omicron       bryanh            bryanh
omicron       ann               ann
# bob has user name robert on these machines
omicron       robert            bob
# bryanh can also connect as guest1
omicron       bryanh            guest1
   </pre></div></div><br class="example-break" /></div></div></body></html>