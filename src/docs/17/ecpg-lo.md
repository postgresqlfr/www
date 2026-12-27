---
title: "34.12. Large Objects"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Large Objects</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-lo.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-lo.html">16</a> / <a href="../15/ecpg-lo.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-library.html" title="34.11. Fonctions de la Librairie">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 34. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-cpp.html" title="34.13. Applications C++">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.11. Fonctions de la Librairie </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.13. Applications <acronym class="acronym">C++</acronym></td></tr></table></div></div>

## 34\.12\. Large Objects { id="ECPG-LO" }

<div class="pgContent"><p>
   Les Large objects ne sont pas supportés directement par ECPG, mais
   les application ECPG peuvent manipuler des large objects au moyen
   des fonctions large objects de la libpq, en obtenant l'objet
   <code class="type">PGconn</code> nécessaire par l'appel de la fonction
   <code class="function">ECPGget_PGconn</code>. (Toutefois, l'utilisation directe
   de la fonction <code class="function">ECPGget_PGconn</code> et la manipulation
   d'objets <code class="type">PGconn</code> devrait être effectuée de façon très
   prudente, et idéalement pas mélangée avec d'autres appels à la base
   par ECPG.)
  </p><p>
   Pour plus de détails à propos de <code class="function">ECPGget_PGconn</code>,
   voyez <a class="xref" href="ecpg-library.html" title="34.11. Fonctions de la Librairie">Section 34.11</a>. Pour les informations sur
   les fonctions d'interfaçage avec les large objects, voyez
   <a class="xref" href="largeobjects.html" title="Chapitre 33. Large Objects">Chapitre 33</a>.
  </p><p>
   Les fonctions large object doivent être appelées dans un bloc de
   transaction, donc quand autocommit est à off, les commandes
   <code class="command">BEGIN</code> doivent être effectuées explicitement.
  </p><p>
   <a class="xref" href="ecpg-lo.html#ECPG-LO-EXAMPLE" title="Exemple 34.2. Programme ECPG Accédant à un Large Object">Exemple 34.2</a> montre un programme de démonstration
   sur les façons de créer, écrire et lire un large object dans une
   application ECPG.
  </p><div class="example" id="ECPG-LO-EXAMPLE"><p class="title"><strong>Exemple 34.2. Programme ECPG Accédant à un Large Object</strong></p><div class="example-contents"><pre class="programlisting">
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;libpq-fe.h&gt;
#include &lt;libpq/libpq-fs.h&gt;

EXEC SQL WHENEVER SQLERROR STOP;

int
main(void)
{
    PGconn     *conn;
    Oid         loid;
    int         fd;
    char        buf[256];
    int         buflen = 256;
    char        buf2[256];
    int         rc;

    memset(buf, 1, buflen);

    EXEC SQL CONNECT TO testdb AS con1;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;

    conn = ECPGget_PGconn("con1");
    printf("conn = %p\n", conn);

    /* créer */
    loid = lo_create(conn, 0);
    if (loid &lt; 0)
        printf("lo_create() failed: %s", PQerrorMessage(conn));

    printf("loid = %d\n", loid);

    /* test d'écriture */
    fd = lo_open(conn, loid, INV_READ|INV_WRITE);
    if (fd &lt; 0)
        printf("lo_open() failed: %s", PQerrorMessage(conn));

    printf("fd = %d\n", fd);

    rc = lo_write(conn, fd, buf, buflen);
    if (rc &lt; 0)
        printf("lo_write() failed\n");

    rc = lo_close(conn, fd);
    if (rc &lt; 0)
        printf("lo_close() failed: %s", PQerrorMessage(conn));

    /* read test */
    fd = lo_open(conn, loid, INV_READ);
    if (fd &lt; 0)
        printf("lo_open() failed: %s", PQerrorMessage(conn));

    printf("fd = %d\n", fd);

    rc = lo_read(conn, fd, buf2, buflen);
    if (rc &lt; 0)
        printf("lo_read() failed\n");

    rc = lo_close(conn, fd);
    if (rc &lt; 0)
        printf("lo_close() failed: %s", PQerrorMessage(conn));

    /* vérifier */
    rc = memcmp(buf, buf2, buflen);
    printf("memcmp() = %d\n", rc);

    /* nettoyer */
    rc = lo_unlink(conn, loid);
    if (rc &lt; 0)
        printf("lo_unlink() failed: %s", PQerrorMessage(conn));

    EXEC SQL COMMIT;
    EXEC SQL DISCONNECT ALL;
    return 0;
}
</pre></div></div><br class="example-break" /></div>
