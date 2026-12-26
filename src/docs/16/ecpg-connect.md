<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.2. Gérer les Connexions à la Base de Données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-concept.html" title="36.1. Le Concept" /><link rel="next" href="ecpg-commands.html" title="36.3. Exécuter des Commandes SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Gérer les Connexions à la Base de Données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-concept.html" title="36.1. Le Concept">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-commands.html" title="36.3. Exécuter des Commandes SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.1. Le Concept </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.3. Exécuter des Commandes SQL</td></tr></table></div><div class="sect1" id="ECPG-CONNECT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.2. Gérer les Connexions à la Base de Données <a href="#ECPG-CONNECT" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-connect.html#ECPG-CONNECTING">36.2.1. Se Connecter au Serveur de Base de Données</a></span></dt><dt><span class="sect2"><a href="ecpg-connect.html#ECPG-SET-CONNECTION">36.2.2. Choisir une connexion</a></span></dt><dt><span class="sect2"><a href="ecpg-connect.html#ECPG-DISCONNECT">36.2.3. Fermer une Connexion</a></span></dt></dl></div><p>
   Si des utilisateurs pour lesquels nous n'avons pas confiance ont accès à
   une base de données qui n'a pas adopté une <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.9.6. Utilisation">méthode sécurisée d'usage des
    schemas</a>, commencez chaque session en supprimant les schémas
   modifiables par tout le monde du paramètre <code class="varname">search_path</code>.
   Par exemple, ajoutez <code class="literal">options=-c search_path=</code> à
   <code class="literal"><em class="replaceable"><code>options</code></em></code> ou exécutez
   <code class="literal">EXEC SQL SELECT pg_catalog.set_config('search_path', '',
    false);</code> tout de suite après la connexion. Cette considération
   n'est pas spécifique à ECPG ; elle s'applique à chaque interface
   permettant d'exécuter des commandes SQL arbitraires.
  </p><p>
   Cette section explique comment ouvrir, fermer, et changer de connexion
   à la base.
  </p><div class="sect2" id="ECPG-CONNECTING"><div class="titlepage"><div><div><h3 class="title">36.2.1. Se Connecter au Serveur de Base de Données <a href="#ECPG-CONNECTING" class="id_link">#</a></h3></div></div></div><p>
    On se connecte à la base de données avec l'ordre suivant:
    </p><pre class="programlisting">
EXEC SQL CONNECT TO <em class="replaceable"><code>cible</code></em> [<span class="optional">AS <em class="replaceable"><code>nom-connexion</code></em></span>] [<span class="optional">USER <em class="replaceable"><code>nom-utilisateur</code></em></span>];
    </pre><p>
    La <em class="replaceable"><code>cible</code></em> peut être spécifiée des façons
    suivantes:

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nomdb</code></em>[<span class="optional">@<em class="replaceable"><code>nomhôte</code></em></span>][<span class="optional">:<em class="replaceable"><code>port</code></em></span>]</code>
      </li><li class="listitem">
       <code class="literal">tcp:postgresql://<em class="replaceable"><code>nomhôte</code></em>[<span class="optional">:<em class="replaceable"><code>port</code></em></span>][<span class="optional">/<em class="replaceable"><code>nomdb</code></em></span>][<span class="optional">?<em class="replaceable"><code>options</code></em></span>]</code>
      </li><li class="listitem">
       <code class="literal">unix:postgresql://nomhôte[<span class="optional">:<em class="replaceable"><code>port</code></em></span>][<span class="optional">/<em class="replaceable"><code>nomdb</code></em></span>][<span class="optional">?<em class="replaceable"><code>options</code></em></span>]</code>
      </li><li class="listitem">
       une chaine SQL littérale contenant une des formes précédentes
      </li><li class="listitem">
       une référence à une variable caractère contenant une des formes précédentes (voyez les exemples)
      </li><li class="listitem">
       <code class="literal">DEFAULT</code>
      </li></ul></div><p>

    La cible de connexion <code class="literal">DEFAULT</code> initie une connexion à la
    base de données par défaut avec l'utilisateur par défaut. Il n'est pas
    nécessaire de préciser séparément un nom d'utilisateur ou un nom de
    connexion dans ce cas.
   </p><p>
    Si vous spécifiez la chaîne de connexion de façon littérale (c'est-à-dire, pas
    par une chaîne littérale ou une référence à une variable), alors
    les constituants de la chaîne suivent les règles de grammaire de SQL normal ;
    par exemple, le <em class="replaceable"><code>hostname</code></em> doit être similaire
    à un ou plusieurs identifiants SQL séparés par des points, et ces identifiants
    seront insensibles à la casse à moins d'être entre guillemets. Les valeurs
    de n'importe quelles <em class="replaceable"><code>options</code></em> doivent être des
    identifiants SQL, des entiers, ou des références de variables. Bien sûr,
    vous pouvez mettre presque n'importe quoi dans un identifiant SQL en le plaçant
    entre guillemets. En pratique, il y a probablement moins de risque d'erreur d'utiliser
    une chaîne littérale (entre simples guillemets) ou une référence de variable que
    d'écrire la chaîne de connexion directement.
   </p><p>
    Il y a aussi plusieurs façons de spécifier le nom de l'utilisateur :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nomutilisateur</code></em></code>
      </li><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nomutilisateur</code></em>/<em class="replaceable"><code>motdepasse</code></em></code>
      </li><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nomutilisateur</code></em> IDENTIFIED BY <em class="replaceable"><code>motdepasse</code></em></code>
      </li><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nomutilisateur</code></em> USING <em class="replaceable"><code>motdepasse</code></em></code>
      </li></ul></div><p>

    Comme précédemment, les paramètres <em class="replaceable"><code>nomutilisateur</code></em> et
    <em class="replaceable"><code>motdepasse</code></em> peuvent être un identifiant SQL,
    une chaîne SQL littérale, ou une référence à une variable caractère.
   </p><p>
    Si la cible de connexion inclut des <em class="replaceable"><code>options</code></em>,
    cela consiste en des spécifications
    <code class="literal"><em class="replaceable"><code>motclé</code></em>=<em class="replaceable"><code>valeur</code></em></code>
    séparées par des esperluettes (<code class="literal">&amp;</code>). Les mots clés
    autorisés sont les mêmes que ceux reconnus par
    <span class="application">libpq</span> (voir <a class="xref" href="libpq-connect.html#LIBPQ-PARAMKEYWORDS" title="34.1.2. Mots clés de la chaîne de connexion">Section 34.1.2</a>). Les espaces sont ignorés avant tout
    <em class="replaceable"><code>mot-clé</code></em> ou <em class="replaceable"><code>valeur</code></em>,
    mais pas à l'intérieur ou après. Notez qu'il n'existe pas de moyens
    d'écrire <code class="literal">&amp;</code> à l'intérieur d'une
    <em class="replaceable"><code>valeur</code></em>.
   </p><p>
    Notez qu'en spécifiant une connexion socket (avec le préfixe
    <code class="literal">unix:</code>), le nom d'hôte doit être exactement
    <code class="literal">localhost</code>. Pour choisir un répertoire de socket
    autre que celui par défaut, écrivez le chemin complet du répertoire
    comme valeur de l'option <code class="varname">host</code> dans la section
    <em class="replaceable"><code>options</code></em> de la cible.
   </p><p>
    Le <em class="replaceable"><code>nom-connexion</code></em> est utilisé pour gérer
    plusieurs connexions dans un programme. Il peut être omis si le programme
    n'utilise qu'une connexion. La connexion la plus récemment ouverte devient
    la connexion courante, qui est utilisée par défaut quand un ordre SQL doit
    être exécuté (voyez plus bas dans ce chapitre).
   </p><p>
    Voici quelques exemples d'ordres <code class="command">CONNECT</code>:
    </p><pre class="programlisting">
EXEC SQL CONNECT TO mabase@sql.mondomaine.com;

EXEC SQL CONNECT TO tcp:postgresql://sql.mondomaine.com/mabase AS maconnexion USER john;

EXEC SQL BEGIN DECLARE SECTION;
const char *cible = "mabase@sql.mondomaine.com";
const char *utilisateur = "john";
const char *motdepasse = "secret";
EXEC SQL END DECLARE SECTION;
 ...
EXEC SQL CONNECT TO :cible USER :utilisateur USING :motdepasse;
/* or EXEC SQL CONNECT TO :cible USER :utilisateur/:motdepasse; */
    </pre><p>
    Le dernier exemple utilise la fonctionnalité dont on parlait précédemment
    sous le nom de références de variable. Vous verrez dans les sections
    finales comment des variables C peuvent être utilisées dans des ordres
    SQL quand vous les préfixez par deux-points.
   </p><p>
    Notez que le format de la cible de connexion n'est pas spécifié dans
    le standard SQL. Par conséquent si vous voulez développer des applications
    portables, vous pourriez vouloir utiliser quelque chose ressemblant au dernier
    exemple pour encapsuler la cible de connexion quelque part.
   </p><p>
    Si des utilisateurs non fiables ont accès à une base de données qui n'a pas
    adopté un <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.9.6. Utilisation">modèle d'utilisation de schémas sécurisés</a>,
    alors commencez chaque session en retirant les schémas accessibles à l'écriture publique
    du <code class="varname">search_path</code>. Par exemple, ajoutez <code class="literal">options=-c search_path=</code>
    aux <code class="literal"><em class="replaceable"><code>options</code></em></code>, ou
    lancez <code class="literal">EXEC SQL SELECT pg_catalog.set_config('search_path', '',
    false);</code> après la connexion. Cette considération n'est pas spécifique à
    ECPG ; elle s'applique à toute interface pour exécuter des commandes SQL arbitraires.
   </p></div><div class="sect2" id="ECPG-SET-CONNECTION"><div class="titlepage"><div><div><h3 class="title">36.2.2. Choisir une connexion <a href="#ECPG-SET-CONNECTION" class="id_link">#</a></h3></div></div></div><p>
    Les ordres des programmes SQL embarqué sont par défaut exécutés dans
    la connexion courante, c'est à dire la plus récemment ouverte. Si
    une application a besoin de gérer plusieurs connexions, alors il y
    a trois façons de le gérer.
   </p><p>
    La première solution est de choisir explicitement une connexion pour
    chaque ordre SQL, par exemple:
    </p><pre class="programlisting">
EXEC SQL AT <em class="replaceable"><code>nom-connexion</code></em> SELECT ...;
    </pre><p>
    Cette option est particulièrement appropriée si l'application a besoin
    d'alterner les accès à plusieurs connexions.
   </p><p>
    Si votre application utilise plusieurs threads d'exécution, ils ne peuvent pas
    utiliser une connexion simultanément. Vous devez soit contrôler explicitement l'accès à
    la connexion (en utilisant des mutexes), ou utiliser une connexion pour chaque thread.
   </p><p>
    La seconde option est d'exécuter un ordre pour changer de connexion
    courante. Cet ordre est:
    </p><pre class="programlisting">
EXEC SQL SET CONNECTION <em class="replaceable"><code>nom-connexion</code></em>;
    </pre><p>
    Cette option est particulièrement pratique si de nombreux ordres doivent
    être exécutés sur la même connexion.
   </p><p>
    Voici un programme exemple qui gère plusieurs connexions à base de données:
    </p><pre class="programlisting">
#include &lt;stdio.h&gt;

EXEC SQL BEGIN DECLARE SECTION;
    char nomdb[1024];
EXEC SQL END DECLARE SECTION;

int
main()
{
    EXEC SQL CONNECT TO basetest1 AS con1 USER utilisateurtest;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
    EXEC SQL CONNECT TO basetest2 AS con2 USER utilisateurtest;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
    EXEC SQL CONNECT TO basetest3 AS con3 USER utilisateurtest;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;

    /* Cette requête serait exécuté dans la dernière base ouverte "basetest3". */
    EXEC SQL SELECT current_database() INTO :nomdb;
    printf("courante=%s (devrait être basetest3)\n", nomdb);

    /* Utiliser "AT" pour exécuter une requête dans "basetest2" */
    EXEC SQL AT con2 SELECT current_database() INTO :nomdb;
    printf("courante=%s (devrait être basetest2)\n", nomdb);

    /* Basculer la connexion courante à "basetest1". */
    EXEC SQL SET CONNECTION con1;

    EXEC SQL SELECT current_database() INTO :nomdb;
    printf("courante=%s (devrait être basetest1)\n", nomdb);

    EXEC SQL DISCONNECT ALL;
    return 0;
}
</pre><p>

   Cet exemple devrait produire cette sortie :
</p><pre class="screen">
courante=basetest3 (devrait être basetest3)
courante=basetest2 (devrait être basetest2)
courante=basetest1 (devrait être basetest1)
</pre><p>
  </p><p>
  La troisième option est de déclarer un identifiant SQL lié à
  la connexion, par exemple :
</p><pre class="programlisting">
EXEC SQL AT <em class="replaceable"><code>connection-name</code></em> DECLARE <em class="replaceable"><code>statement-name</code></em> STATEMENT;
EXEC SQL PREPARE <em class="replaceable"><code>statement-name</code></em> FROM :<em class="replaceable"><code>dyn-string</code></em>;
</pre><p>
   Une fois que vous avez lié l'identifiant SQL à la connexion, vous exécutez le SQL
   dynamique sans clause AT. Notez que cette option se comporte comme les
   directives préprocesseurs, ainsi le lien n'est actif que dans le fichier.
  </p><p>
   Voici un exemple de programme utilisant cette option :
</p><pre class="programlisting">
#include &lt;stdio.h&gt;

EXEC SQL BEGIN DECLARE SECTION;
char dbname[128];
char *dyn_sql = "SELECT current_database()";
EXEC SQL END DECLARE SECTION;

int main(){
  EXEC SQL CONNECT TO postgres AS con1;
  EXEC SQL CONNECT TO testdb AS con2;
  EXEC SQL AT con1 DECLARE stmt STATEMENT;
  EXEC SQL PREPARE stmt FROM :dyn_sql;
  EXEC SQL EXECUTE stmt INTO :dbname;
  printf("%s\n", dbname);

  EXEC SQL DISCONNECT ALL;
  return 0;
}
</pre><p>

   Cet exemple produira cette sortie, même si la connexion par défaut est testdb :
</p><pre class="screen">
postgres
    </pre><p>
   </p></div><div class="sect2" id="ECPG-DISCONNECT"><div class="titlepage"><div><div><h3 class="title">36.2.3. Fermer une Connexion <a href="#ECPG-DISCONNECT" class="id_link">#</a></h3></div></div></div><p>
    Pour fermer une connexion, utilisez l'ordre suivant :
    </p><pre class="programlisting">
EXEC SQL DISCONNECT [<span class="optional"><em class="replaceable"><code>connexion</code></em></span>];
    </pre><p>
    La <em class="replaceable"><code>connexion</code></em> peut être spécifiée des façons
    suivantes:

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem">
       <code class="literal"><em class="replaceable"><code>nom-connexion</code></em></code>
      </li><li class="listitem">
       <code class="literal">CURRENT</code>
      </li><li class="listitem">
       <code class="literal">ALL</code>
      </li></ul></div><p>

    Si aucun nom de connexion n'est spécifié, la connexion courante est
    fermée.
   </p><p>
    C'est une bonne pratique qu'une application ferme toujours explicitement
    toute connexion qu'elle a ouverte.
   </p></div></div></div></body></html>