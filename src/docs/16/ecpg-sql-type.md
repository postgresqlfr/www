---
title: "TYPE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">TYPE</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-type.html">18</a> / <a href="../17/ecpg-sql-type.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-sql-type.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-set-descriptor.html" title="SET DESCRIPTOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-var.html" title="VAR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SET DESCRIPTOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> VAR</td></tr></table></div><a id="ECPG-SQL-TYPE"></a><div class="titlepage"></div></div>

## TYPE

<div class="pgContent"><p>TYPE — définit un nouveau type de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
TYPE <em class="replaceable"><code>nom_type</code></em> IS <em class="replaceable"><code>ctype</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.17.3" }

<div class="pgContent"><p>
    La commande <code class="command">TYPE</code> définit un nouveau type C. C'est
    équivalent à mettre un <code class="literal">typedef</code> dans une section
    declare.
   </p><p>
    Cette commande n'est reconnue que quand <code class="command">ecpg</code>
    est exécutée avec l'option <code class="option">-c</code>.
   </p></div>

## Paramètres { id="id-1.7.5.20.17.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-TYPE-TYPE-NAME"><span class="term"><em class="replaceable"><code>nom_type</code></em></span> <a href="#ECPG-SQL-TYPE-TYPE-NAME" class="id_link">#</a></dt><dd><p>
       Le nom du nouveau type. Ce doit être un nom de type valide en C.
      </p></dd><dt id="ECPG-SQL-TYPE-CTYPE"><span class="term"><em class="replaceable"><code>ctype</code></em></span> <a href="#ECPG-SQL-TYPE-CTYPE" class="id_link">#</a></dt><dd><p>
       Une spécification de type C.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.17.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL TYPE customer IS
    struct
    {
        varchar name[50];
        int     phone;
    };

EXEC SQL TYPE cust_ind IS
    struct ind
    {
        short   name_ind;
        short   phone_ind;
    };

EXEC SQL TYPE c IS char reference;
EXEC SQL TYPE ind IS union { int integer; short smallint; };
EXEC SQL TYPE intarray IS int[AMOUNT];
EXEC SQL TYPE str IS varchar[BUFFERSIZ];
EXEC SQL TYPE string IS char[11];
   </pre><p>
    Voici un programme de démonstration qui utilise
    <code class="command">EXEC SQL TYPE</code>:
    </p><pre class="programlisting">
EXEC SQL WHENEVER SQLERROR SQLPRINT;

EXEC SQL TYPE tt IS
    struct
    {
        varchar v[256];
        int     i;
    };

EXEC SQL TYPE tt_ind IS
    struct ind {
        short   v_ind;
        short   i_ind;
    };

int
main(void)
{
EXEC SQL BEGIN DECLARE SECTION;
    tt t;
    tt_ind t_ind;
EXEC SQL END DECLARE SECTION;

    EXEC SQL CONNECT TO testdb AS con1;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;

    EXEC SQL SELECT current_database(), 256 INTO :t:t_ind LIMIT 1;

    printf("t.v = %s\n", t.v.arr);
    printf("t.i = %d\n", t.i);

    printf("t_ind.v_ind = %d\n", t_ind.v_ind);
    printf("t_ind.i_ind = %d\n", t_ind.i_ind);

    EXEC SQL DISCONNECT con1;

    return 0;
}
    </pre><p>

    La sortie de ce programme ressemble à ceci:
    </p><pre class="screen">
t.v = testdb
t.i = 256
t_ind.v_ind = 0
t_ind.i_ind = 0
    </pre><p>
   </p></div>

## Compatibilité { id="id-1.7.5.20.17.6" }

<div class="pgContent"><p>
    La commande <code class="command">TYPE</code> est une extension PostgreSQL.
   </p></div>
