<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>47.6. Exemples</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-visibility.html" title="47.5. Visibilité des modifications de données" /><link rel="next" href="bgworker.html" title="Chapitre 48. Processus en tâche de fond (background worker)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Exemples</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-visibility.html" title="47.5. Visibilité des modifications de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="bgworker.html" title="Chapitre 48. Processus en tâche de fond (background worker)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.5. Visibilité des modifications de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 48. Processus en tâche de fond (background worker)</td></tr></table></div><div class="sect1" id="SPI-EXEMPLES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">47.6. Exemples <a href="#SPI-EXEMPLES" class="id_link">#</a></h2></div></div></div><p>
    Cette section contient un exemple très simple d'utilisation de SPI. La
    fonction C <code class="function">execq</code> prend une commande SQL comme
    premier argument et un compteur de lignes comme second, exécute la commande
    en utilisant <code class="function">SPI_exec</code> et renvoie le nombre de lignes
    qui ont été traitées par la commande. Vous trouverez des exemples plus
    complexes pour SPI dans l'arborescence source dans
    <code class="filename">src/test/regress/regress.c</code> et dans le module
    <a class="xref" href="contrib-spi.html" title="F.41. spi -- exemples et fonctionnalités du Server Programming Interface">spi</a>.
   </p><pre class="programlisting">#include "postgres.h"

#include "executor/spi.h"
#include "utils/builtins.h"

PG_MODULE_MAGIC;

PG_FUNCTION_INFO_V1(execq);

Datum
execq(PG_FUNCTION_ARGS)
{
    char *command;
    int cnt;
    int ret;
    uint64 proc;

    /* Convert given text object to a C string */
    command = text_to_cstring(PG_GETARG_TEXT_PP(0));
    cnt = PG_GETARG_INT32(1);

    SPI_connect();

    ret = SPI_exec(command, cnt);

    proc = SPI_processed;

    /*
     * Si des lignes ont été récupérées,
     * alors les afficher via elog(INFO).
     */
    if (ret &gt; 0 &amp;&amp; SPI_tuptable != NULL)
    {
        SPITupleTable *tuptable = SPI_tuptable;
        TupleDesc tupdesc = tuptable-&gt;tupdesc;
        char buf[8192];
        int64 j;

        for (j = 0; j &lt; tuptable-&gt;numvals; j++)
        {
            HeapTuple tuple = tuptable-&gt;vals[j];
            int i;

            for (i = 1, buf[0] = 0; i &lt;= tupdesc-&gt;natts; i++)
                snprintf(buf + strlen(buf), sizeof(buf) - strlen(buf), " %s%s",
                        SPI_getvalue(tuple, tupdesc, i),
                        (i == tupdesc-&gt;natts) ? " " : " |");
            elog(INFO, "EXECQ: %s", buf);
        }
    }

    SPI_finish();
    pfree(command);

    PG_RETURN_INT64(proc);
}
                                                          </pre><p>
                                                           Voici comment déclarer la fonction après l'avoir compilée en
                                                           une bibliothèque partagée (les détails sont dans <a class="xref" href="xfunc-c.html#DFUNC" title="38.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 38.10.5</a>) :

                                                           </p><pre class="programlisting">CREATE FUNCTION execq(text, integer) RETURNS int8
    AS '<em class="replaceable"><code>filename</code></em>'
    LANGUAGE C STRICT;
                                                           </pre><p>
                                                          </p><p>
                                                           Voici une session d'exemple :

                                                           </p><pre class="programlisting">=&gt; SELECT execq('CREATE TABLE a (x integer)', 0);
 execq
-------
     0
(1 row)

=&gt; INSERT INTO a VALUES (execq('INSERT INTO a VALUES (0)', 0));
INSERT 0 1
=&gt; SELECT execq('SELECT * FROM a', 0);
INFO:  EXECQ:  0    <em class="lineannotation"><span class="lineannotation">-- inséré par execq</span></em>
INFO:  EXECQ:  1    <em class="lineannotation"><span class="lineannotation">-- retourné par execq et inséré par l'INSERT précédent</span></em>

 execq
-------
     2
(1 row)

=&gt; SELECT execq('INSERT INTO a SELECT x + 2 FROM a RETURNING *', 1);
INFO:  EXECQ:  2    <em class="lineannotation"><span class="lineannotation">-- 0 + 2, puis l'exécution est arrếtée par le décompte</span></em>
 execq
-------
     1
(1 row)

=&gt; SELECT execq('SELECT * FROM a', 10);
INFO:  EXECQ:  0
INFO:  EXECQ:  1
INFO:  EXECQ:  2

 execq
-------
     3              <em class="lineannotation"><span class="lineannotation">-- 10 est la valeur maximale, 3 est le vrai nombre de lignes</span></em>
(1 row)

=&gt; SELECT execq('INSERT INTO a SELECT x + 10 FROM a', 1);
 execq
-------
     3              <em class="lineannotation"><span class="lineannotation">-- toutes les lignes traitées ; le décompte ne le stoppe pas parce que rien n'est renvoyé</span></em>
(1 row)

=&gt; SELECT * FROM a;
 x
----
  0
  1
  2
 10
 11
 12
(6 rows)

=&gt; DELETE FROM a;
DELETE 6
=&gt; INSERT INTO a VALUES (execq('SELECT * FROM a', 0) + 1);
INSERT 0 1
=&gt; SELECT * FROM a;
 x
---
 1                  <em class="lineannotation"><span class="lineannotation">-- 0 (aucune ligne dans a) + 1</span></em>
(1 row)

=&gt; INSERT INTO a VALUES (execq('SELECT * FROM a', 0) + 1);
INFO:  EXECQ:  1
INSERT 0 1
=&gt; SELECT * FROM a;
 x
---
 1
 2                  <em class="lineannotation"><span class="lineannotation">-- 1 (il y avait une ligne dans a) + 1</span></em>
(2 rows)

-- Ceci montre la règle de visibilité de modifications de données :
<em class="lineannotation"><span class="lineannotation">-- This demonstrates the data changes visibility rule.</span></em>
<em class="lineannotation"><span class="lineannotation">-- execq is called twice and sees different numbers of rows each time:</span></em>

=&gt; INSERT INTO a SELECT execq('SELECT * FROM a', 0) * x FROM a;
INFO:  EXECQ:  1    <em class="lineannotation"><span class="lineannotation">-- résultats du premier execq</span></em>
INFO:  EXECQ:  2
INFO:  EXECQ:  1    <em class="lineannotation"><span class="lineannotation">-- résultats du second execq</span></em>
INFO:  EXECQ:  2
INFO:  EXECQ:  2
INSERT 0 2
=&gt; SELECT * FROM a;
 x
---
 1
 2
 2                  <em class="lineannotation"><span class="lineannotation">-- 2 lignes * 1 (x dans la première ligne)</span></em>
 6                  <em class="lineannotation"><span class="lineannotation">-- 3 lignes (2 + 1 tout juste inséré) * 2 (x dans la deuxième ligne)</span></em>
(4 rows)
   </pre><p>
  </p></div></div></body></html>