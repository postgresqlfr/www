---
title: "36.13. Applications C++"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Applications <acronym class="acronym">C++</acronym></span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-cpp.html">18</a> / <a href="../17/ecpg-cpp.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-cpp.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-lo.html" title="36.12. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.12. Large Objects</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-cpp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">36.14. Commandes SQL Embarquées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.13\. Applications <acronym class="acronym">C\+\+</acronym> { id="ECPG-CPP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-cpp.html#ECPG-CPP-SCOPE">36.13.1. Portée des Variable Hôtes</a></span></dt><dt><span class="sect2"><a href="ecpg-cpp.html#ECPG-CPP-AND-C">36.13.2. Développement d'application C++ avec un Module Externe en C</a></span></dt></dl></div><p>
   ECPG a un support limité pour les applications C++. Cette
   section décrit certains pièges.
  </p><p>
   Le préprocesseur <code class="command">ecpg</code> prend un fichier
   d'entrée écrit en C (ou quelque chose qui ressemble à du C) et
   des commandes SQL embarquées, et convertit les commandes SQL
   embarquées dans des morceaux de langage, et finalement génère
   un fichier <code class="filename">.c</code>. Les déclarations de fichiers
   d'entête des fonctions de librairie utilisées par les morceaux
   de langage C que génère <code class="command">ecpg</code> sont entourées de
   blocs <code class="literal">extern "C" { ... }</code> quand ils sont
   utilisés en C++, ils devraient donc fonctionner de façon transparente
   en C++.
  </p><p>
   En général, toutefois, le préprocesseur <code class="command">ecpg</code>
   ne comprend que le C; il ne gère pas la syntaxe spéciale et les
   mots réservés du langage C++. Par conséquent, du code SQL embarqué
   écrit dans du code d'une application C++ qui utilise des fonctionnalités
   compliquées spécifiques au C++ pourrait ne pas être préprocessé
   correctement ou pourrait ne pas fonctionner comme prévu.
  </p><p>
   Une façon sûre d'utiliser du code SQL embarqué dans une application
   C++ est de cacher les appels à ECPG dans un module C, que le code
   C++ de l'application appelle pour accéder à la base, et lier ce module
   avec le reste du code C++. Voyez <a class="xref" href="ecpg-cpp.html#ECPG-CPP-AND-C" title="36.13.2. Développement d'application C++ avec un Module Externe en C">Section 36.13.2</a>
   à ce sujet.
  </p></div>

### 36\.13\.1\. Portée des Variable Hôtes { id="ECPG-CPP-SCOPE" }

<div class="pgContent"><p>
    Le préprocesseur <code class="command">ecpg</code> comprend la porté des
    variables C. Dans le langage C, c'est plutôt simple parce que la
    portée des variables ne dépend que du bloc de code dans lequel
    elle se trouve. En C++, par contre, les variables d'instance sont
    référencées dans un bloc de code différent de la position de déclaration,
    ce qui fait que le préprocesseur <code class="command">ecpg</code> ne comprendra
    pas la portée des variables d'instance.
   </p><p>
    Par exemple, dans le cas suivant, le préprocesseur <code class="command">ecpg</code>
    ne peut pas trouver de déclaration pour la variable <code class="literal">dbname</code>
    dans la méthode <code class="literal">test</code>, une erreur va donc se produire.

</p><pre class="programlisting">
class TestCpp
{
    EXEC SQL BEGIN DECLARE SECTION;
    char dbname[1024];
    EXEC SQL END DECLARE SECTION;

  public:
    TestCpp();
    void test();
    ~TestCpp();
};

TestCpp::TestCpp()
{
    EXEC SQL CONNECT TO testdb1;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
}

void Test::test()
{
    EXEC SQL SELECT current_database() INTO :dbname;
    printf("current_database = %s\n", dbname);
}

TestCpp::~TestCpp()
{
    EXEC SQL DISCONNECT ALL;
}
   </pre><p>

   Ce code génèrera une erreur comme celle qui suit :
   </p><pre class="screen">
<strong class="userinput"><code>ecpg test_cpp.pgc</code></strong>
test_cpp.pgc:28: ERROR: variable "dbname" is not declared
   </pre><p>
  </p><p>
   Pour éviter ce problème de portée, la méthode <code class="literal">test</code>
   pourrait être modifiée pour utiliser une variable locale comme stockage
   intermédiaire. Mais cette approche n'est qu'un mauvais contournement,
   parce qu'elle rend le code peu élégant et réduit la performance.

   </p><pre class="programlisting">
void TestCpp::test()
{
    EXEC SQL BEGIN DECLARE SECTION;
    char tmp[1024];
    EXEC SQL END DECLARE SECTION;

    EXEC SQL SELECT current_database() INTO :tmp;
    strlcpy(dbname, tmp, sizeof(tmp));

    printf("current_database = %s\n", dbname);
}
   </pre><p>
  </p></div>

### 36\.13\.2\. Développement d'application C\+\+ avec un Module Externe en C { id="ECPG-CPP-AND-C" }

<div class="pgContent"><p>
   Si vous comprenez ces limitations techniques du préprocesseur
   <code class="command">ecpg</code> en C++, vous arriverez peut-être à la conclusion
   que lier des objets C et C++ au moment du link pour permettre à des
   applications C++ d'utiliser les fonctionnalités d'ECPG pourrait
   être mieux que d'utiliser des commandes SQL embarquées dans du code
   C++ directement. Cette section décrit un moyen de séparer des commandes
   SQL embarquées du code d'une application C++ à travers un exemple simple.
   Dans cet exemple, l'application est implémentée en C++, alors que
   C et ECPG sont utilisés pour se connecter au serveur PostgreSQL.
  </p><p>
   Trois types de fichiers devront être créés: un fichier C
   (<code class="filename">*.pgc</code>), un fichier d'entête, et un fichier C++ :

   </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-CPP-AND-C-TEST-MOD-PGC"><span class="term"><code class="filename">test_mod.pgc</code></span> <a href="#ECPG-CPP-AND-C-TEST-MOD-PGC" class="id_link">#</a></dt><dd><p>
       Un module de routines pour exécuter des commandes SQL embarquées en C.
       Il sera converti en <code class="filename">test_mod.c</code> par le préprocesseur.

       </p><pre class="programlisting">
#include "test_mod.h"
#include &lt;stdio.h&gt;

void
db_connect()
{
    EXEC SQL CONNECT TO testdb1;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
}

void
db_test()
{
    EXEC SQL BEGIN DECLARE SECTION;
    char dbname[1024];
    EXEC SQL END DECLARE SECTION;

    EXEC SQL SELECT current_database() INTO :dbname;
    printf("current_database = %s\n", dbname);
}

void
db_disconnect()
{
    EXEC SQL DISCONNECT ALL;
}
       </pre><p>
      </p></dd><dt id="ECPG-CPP-AND-C-TEST-MOD-H"><span class="term"><code class="filename">test_mod.h</code></span> <a href="#ECPG-CPP-AND-C-TEST-MOD-H" class="id_link">#</a></dt><dd><p>
       Un fichier d'entête avec les déclarations des fonctions
       du module C (<code class="filename">test_mod.pgc</code>). Il est inclus
       par <code class="filename">test_cpp.cpp</code>. Ce fichier devra avoir un
       bloc <code class="literal">extern "C"</code> autour des déclarations,
       parce qu'il sera lié à partir d'un module C++.

       </p><pre class="programlisting">
#ifdef __cplusplus
extern "C" {
#endif

void db_connect();
void db_test();
void db_disconnect();

#ifdef __cplusplus
}
#endif
       </pre><p>
      </p></dd><dt id="ECPG-CPP-AND-C-TEST-CPP-CPP"><span class="term"><code class="filename">test_cpp.cpp</code></span> <a href="#ECPG-CPP-AND-C-TEST-CPP-CPP" class="id_link">#</a></dt><dd><p>
       Le code principal de l'application, incluant
       la routine <code class="function">main</code>, et dans cet exemple
       une classe C++.

       </p><pre class="programlisting">
#include "test_mod.h"

class TestCpp
{
  public:
    TestCpp();
    void test();
    ~TestCpp();
};

TestCpp::TestCpp()
{
    db_connect();
}

void
TestCpp::test()
{
    db_test();
}

TestCpp::~TestCpp()
{
    db_disconnect();
}

int
main(void)
{
    TestCpp *t = new TestCpp();

    t-&gt;test();
    return 0;
}
       </pre><p>
      </p></dd></dl></div><p>
  </p><p>
   Pour construire l'application, procédez comme suit. Convertissez
   <code class="filename">test_mod.pgc</code> en <code class="filename">test_mod.c</code> en
   lançant <code class="command">ecpg</code>, et générez
   <code class="filename">test_mod.o</code> en compilant
   <code class="filename">test_mod.c</code> avec le compilateur C:
   </p><pre class="programlisting">
ecpg -o test_mod.c test_mod.pgc
cc -c test_mod.c -o test_mod.o
   </pre><p>
  </p><p>
   Puis, générez <code class="filename">test_cpp.o</code> en compilant
   <code class="filename">test_cpp.cpp</code> avec le compilateur C++:
   </p><pre class="programlisting">
c++ -c test_cpp.cpp -o test_cpp.o
   </pre><p>
  </p><p>
   Finalement, liez ces objets, <code class="filename">test_cpp.o</code>
   et <code class="filename">test_mod.o</code>, dans un exécutable, en utilisant
   le compilateur C++:
   </p><pre class="programlisting">
c++ test_cpp.o test_mod.o -lecpg -o test_cpp
   </pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-lo.html" title="36.12. Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.12. Large Objects</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-cpp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">36.14. Commandes SQL Embarquées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/ecpg-cpp.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
