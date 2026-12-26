<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.5. SQL Dynamique</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-variables.html" title="36.4. Utiliser des Variables Hôtes" /><link rel="next" href="ecpg-pgtypes.html" title="36.6. Librairie pgtypes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">SQL Dynamique</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-variables.html" title="36.4. Utiliser des Variables Hôtes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-pgtypes.html" title="36.6. Librairie pgtypes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.4. Utiliser des Variables Hôtes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.6. Librairie pgtypes</td></tr></table></div><div class="sect1" id="ECPG-DYNAMIC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.5. SQL Dynamique <a href="#ECPG-DYNAMIC" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-dynamic.html#ECPG-DYNAMIC-WITHOUT-RESULT">36.5.1. Exécuter des Ordres SQL Dynamiques sans Jeu de Donnée</a></span></dt><dt><span class="sect2"><a href="ecpg-dynamic.html#ECPG-DYNAMIC-INPUT">36.5.2. Exécuter une requête avec des paramètres d'entrée</a></span></dt><dt><span class="sect2"><a href="ecpg-dynamic.html#ECPG-DYNAMIC-WITH-RESULT">36.5.3. Exécuter une Requête avec un Jeu de Données</a></span></dt></dl></div><p>
   Fréquemment, les ordres SQL particuliers qu'une application doit
   exécuter sont connus au moment où l'application est écrite. Dans
   certains cas, par contre, les ordres SQL sont composés à l'exécution
   ou fournis par une source externe. Dans ces cas, vous ne pouvez
   pas embarquer les ordres SQL directement dans le code source C, mais
   il y a une fonctionnalité qui vous permet d'exécuter des ordres SQL
   que vous fournissez dans une variable de type chaîne.
  </p><div class="sect2" id="ECPG-DYNAMIC-WITHOUT-RESULT"><div class="titlepage"><div><div><h3 class="title">36.5.1. Exécuter des Ordres SQL Dynamiques sans Jeu de Donnée <a href="#ECPG-DYNAMIC-WITHOUT-RESULT" class="id_link">#</a></h3></div></div></div><p>
    La façon la plus simple d'exécuter un ordre SQL dynamique est d'utiliser la
    commande <code class="command">EXECUTE IMMEDIATE</code>. Par exemple :
    </p><pre class="programlisting">
EXEC SQL BEGIN DECLARE SECTION;
const char *stmt = "CREATE TABLE test1 (...);";
EXEC SQL END DECLARE SECTION;

EXEC SQL EXECUTE IMMEDIATE :stmt;
    </pre><p>
    <code class="command">EXECUTE IMMEDIATE</code> peut être utilisé
    pour des ordres SQL qui ne retournent pas de données (par exemple,
    LDD, <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
    <code class="command">DELETE</code>). Vous ne pouvez pas exécuter d'ordres
    qui ramènent des données (par exemple, <code class="command">SELECT</code>)
    de cette façon. La prochaine section décrit comment le faire.
   </p></div><div class="sect2" id="ECPG-DYNAMIC-INPUT"><div class="titlepage"><div><div><h3 class="title">36.5.2. Exécuter une requête avec des paramètres d'entrée <a href="#ECPG-DYNAMIC-INPUT" class="id_link">#</a></h3></div></div></div><p>
    Une façon plus puissante d'exécuter des ordres SQL arbitraires
    est de les préparer une fois et d'exécuter la requête préparée aussi
    souvent que vous le souhaitez. Il est aussi possible de préparer une
    version généralisé d'une requête et d'ensuite en exécuter des versions
    spécifiques par substitution de paramètres. Quand vous préparez la requête,
    mettez des points d'interrogation où vous voudrez substituer des
    paramètres ensuite. Par exemple :
    </p><pre class="programlisting">
EXEC SQL BEGIN DECLARE SECTION;
const char *stmt = "INSERT INTO test1 VALUES(?, ?);";
EXEC SQL END DECLARE SECTION;

EXEC SQL PREPARE mystmt FROM :stmt;
 ...
EXEC SQL EXECUTE mystmt USING 42, 'foobar';
    </pre><p>
   </p><p>
    Quand vous n'avez plus besoin de la requête préparée, vous devriez
    la désallouer :
    </p><pre class="programlisting">
EXEC SQL DEALLOCATE PREPARE <em class="replaceable"><code>name</code></em>;
    </pre><p>
   </p></div><div class="sect2" id="ECPG-DYNAMIC-WITH-RESULT"><div class="titlepage"><div><div><h3 class="title">36.5.3. Exécuter une Requête avec un Jeu de Données <a href="#ECPG-DYNAMIC-WITH-RESULT" class="id_link">#</a></h3></div></div></div><p>
    Pour exécuter une requête SQL avec une seule ligne de résultat,
    vous pouvez utiliser <code class="command">EXECUTE</code>. Pour enregistrer
    le résultat, ajoutez une clause <code class="literal">INTO</code>.
    </p><pre class="programlisting">
EXEC SQL BEGIN DECLARE SECTION;
const char *stmt = "SELECT a, b, c FROM test1 WHERE a &gt; ?";
int v1, v2;
VARCHAR v3[50];
EXEC SQL END DECLARE SECTION;

EXEC SQL PREPARE mystmt FROM :stmt;
 ...
EXEC SQL EXECUTE mystmt INTO :v1, :v2, :v3 USING 37;

    </pre><p>
    Une commande <code class="command">EXECUTE</code> peut avoir une clause
    <code class="literal">INTO</code>, une clause <code class="literal">USING</code>,
    les deux, ou aucune.
   </p><p>
    Si une requête peut ramener plus d'un enregistrement, un curseur
    devrait être utilisé, comme dans l'exemple suivant.
    Voyez <a class="xref" href="ecpg-commands.html#ECPG-CURSORS" title="36.3.2. Utiliser des Curseurs">Section 36.3.2</a>  pour plus de détails à
    propos des curseurs.)
    </p><pre class="programlisting">
EXEC SQL BEGIN DECLARE SECTION;
char dbaname[128];
char datname[128];
char *stmt = "SELECT u.usename as dbaname, d.datname "
             "  FROM pg_database d, pg_user u "
             "  WHERE d.datdba = u.usesysid";
EXEC SQL END DECLARE SECTION;

EXEC SQL CONNECT TO testdb AS con1 USER testuser;
EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;

EXEC SQL PREPARE stmt1 FROM :stmt;

EXEC SQL DECLARE cursor1 CURSOR FOR stmt1;
EXEC SQL OPEN cursor1;

EXEC SQL WHENEVER NOT FOUND DO BREAK;

while (1)
{
    EXEC SQL FETCH cursor1 INTO :dbaname,:datname;
    printf("dbaname=%s, datname=%s\n", dbaname, datname);
}

EXEC SQL CLOSE cursor1;

EXEC SQL COMMIT;
EXEC SQL DISCONNECT ALL;
    </pre><p>
   </p></div></div></div></body></html>