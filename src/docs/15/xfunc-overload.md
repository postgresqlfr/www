---
title: "38.6. Surcharge des fonctions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Surcharge des fonctions</span><div class="supported-versions">Supported Versions: <a href="../18/xfunc-overload.html">18</a> / <a href="../17/xfunc-overload.html">17</a> / <a href="../16/xfunc-overload.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.5. Fonctions en langage de requêtes (SQL)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-overload.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">38.7. Catégories de volatilité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.6\. Surcharge des fonctions { id="XFUNC-OVERLOAD" }

<div class="pgContent"><a id="id-1.8.3.9.2" class="indexterm"></a><p>
     Plusieurs fonctions peuvent être définies avec le même nom SQL à condition
     que les arguments soient différents. En d'autres termes, les noms de
     fonction peuvent être <em class="firstterm">surchargés</em>. Que vous l'utilisiez
     ou non, cette possibilité implique des précautions au niveau de la
     sécurité lors de l'appel de fonctions dans les bases de données où
     certains utilisateurs ne font pas confiance aux autres utilisateurs ;
     voir <a class="xref" href="typeconv-func.html" title="10.3. Fonctions">Section 10.3</a>. Quand une
     requête est exécutée, le serveur déterminera la fonction à appeler à
     partir des types de données des arguments et du nombre d'arguments. La
     surcharge peut aussi être utilisée pour simuler des fonctions avec un
     nombre variable d'arguments jusqu'à un nombre maximum fini.
    </p><p>
     Lors de la création d'une famille de fonctions surchargées, vous devriez
     être attentif à ne pas créer d'ambiguïtés. Par exemple, avec les
     fonctions :
     </p></div>

```sql
CREATE FUNCTION test(int, real) RETURNS ...
CREATE FUNCTION test(smallint, double precision) RETURNS ...
```

<div class="pgContent"><p>
      Savoir quelle fonction sera appelée avec une entrée triviale comme
      <code class="literal">test(1, 1.5)</code> n'est pas immédiatement clair. Les
      règles de résolution actuellement implémentées sont décrites dans le
      <a class="xref" href="typeconv.html" title="Chapitre 10. Conversion de types">Chapitre 10</a> mais il est déconseillé de concevoir un
      système qui serait basé subtilement sur ce comportement.
      </p><p>
        Une fonction qui prend un seul argument d'un type composite devrait
        généralement ne pas avoir le même nom que tout attribut (champ) de
        ce type. Rappelez-vous que <code class="literal"><em class="replaceable"><code>attribut</code></em>(<em class="replaceable"><code>table</code></em>)</code> est
        considéré comme équivalent à <code class="literal"><em class="replaceable"><code>table</code></em>.<em class="replaceable"><code>attribut</code></em></code>. Dans
        le cas où il existe une ambiguïté entre une fonction sur un type
        composite et sur un attribut d'un type composite, l'attribut sera
        toujours utilisé. Il est possible de contourner ce choix en
        qualifiant le nom de la fonction avec celui du schéma (c'est-à-dire
        <code class="literal"><em class="replaceable"><code>schema</code></em>.<em class="replaceable"><code>fonction</code></em>(<em class="replaceable"><code>table</code></em>)</code>)
        mais il est préférable d'éviter le problème en ne choisissant aucun nom
        conflictuel.
      </p><p>
       Un autre conflit possible se trouve entre les fonctions variadic et les
       autres. En fait, il est possible de créer à la fois
       <code class="literal">foo(numeric)</code> et <code class="literal">foo(VARIADIC numeric[])</code>.
       Dans ce cas, il n'est pas simple de savoir lequel sera sélectionné lors
       d'un appel avec un seul argument numérique, par exemple
       <code class="literal">foo(10.1)</code>. La règle est que la fonction apparaissant
       plus tôt dans le chemin des schémas est utilisé. De même, si les deux
       fonctions sont dans le même schéma, la non variadic est préféré.
      </p><p>
        Lors de la surcharge de fonctions en langage C, il existe une
        contrainte supplémentaire : le nom C de chaque fonction dans la
        famille des fonctions surchargées doit être différent des noms C de
        toutes les autres fonctions, soit internes soit chargées dynamiquement
        Si cette règle est violée, le comportement n'est pas portable. Vous
        pourriez obtenir une erreur de l'éditeur de lien ou une des fonctions
        sera appelée (habituellement l'interne). L'autre forme de clause
        <code class="literal">AS</code> pour la commande SQL <code class="command">CREATE
        FUNCTION</code> découple le nom de la fonction SQL à partir du
        nom de la fonction dans le code source C. Par exemple :
</p></div>

```sql
CREATE FUNCTION test(int) RETURNS int
    AS 'filename', 'test_1arg'
LANGUAGE C;
CREATE FUNCTION test(int, int) RETURNS int
    AS 'filename', 'test_2arg'
LANGUAGE C;
     
```

<div class="pgContent"><p>
     Les noms des fonctions C reflètent ici une des nombreuses conventions
     possibles.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.5. Fonctions en langage de requêtes (SQL)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xfunc-overload.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">38.7. Catégories de volatilité des fonctions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/xfunc-overload.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xfunc.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
