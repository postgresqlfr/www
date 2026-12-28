---
title: "D.3. Limitations XML et conformité à SQL/XML"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="features.html">Conformité SQL</a></span> » <span class="breadcrumb-node">Limitations XML et conformité à SQL/XML</span><div class="supported-versions">Supported Versions: <a href="../18/xml-limits-conformance.html">18</a> / <strong>17</strong> / <a href="../16/xml-limits-conformance.html">16</a> / <a href="../15/xml-limits-conformance.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="unsupported-features-sql-standard.html" title="D.2. Fonctionnalités non supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> D.2. Fonctionnalités non supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="features.html" title="Annexe D. Conformité SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xml-limits-conformance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release.html" title="Annexe E. Notes de version">Annexe E. Notes de version <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## D\.3\. Limitations XML et conformité à SQL/XML { id="XML-LIMITS-CONFORMANCE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="xml-limits-conformance.html#FUNCTIONS-XML-LIMITS-XPATH1">D.3.1. Les requêtes sont limitées à XPath 1.0</a></span></dt><dt><span class="sect2"><a href="xml-limits-conformance.html#FUNCTIONS-XML-LIMITS-POSTGRESQL">D.3.2. 
    Limites accidentelles de l'implémentation
   </a></span></dt></dl></div><a id="id-1.11.5.14.2" class="indexterm"></a><p>
   Des révisions significatives aux spécifications liées à XML dans ISO/IEC
   9075-14 (SQL/XML) ont été introduites par SQL:2006.
   L'implémentation <span class="productname">PostgreSQL</span> du type de données
   XML et des fonctions associées suivent en grande partie l'édition
   précédente de 2003, avec quelques emprunts dans les éditions suivantes. En
   particulier :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Où le standard actuel fournit une famille de types de données XML pour
      contenir un <span class="quote">« <span class="quote">document</span> »</span> ou <span class="quote">« <span class="quote">content</span> »</span> dans des
      variantes non typées ou typées par schéma XML, et un type
      <code class="type">XML(SEQUENCE)</code> pour contenir des parties arbitraires de
      contenu XML, <span class="productname">PostgreSQL</span> fournit le seul type
      <code class="type">xml</code>, qui peut contenir un <span class="quote">« <span class="quote">document</span> »</span> ou
      <span class="quote">« <span class="quote">content</span> »</span>. Il n'y a aucun équivalent au type
      <span class="quote">« <span class="quote">sequence</span> »</span>standard.
     </p></li><li class="listitem"><p>
      <span class="productname">PostgreSQL</span> fournit deux fonctions introduites
      par SQL:2006, mais dans des variantes qui utilisent le langage XPath
      1.0, plutôt que XML Query comme spécifié pour elles dans le standard.
     </p></li><li class="listitem"><p>
      <span class="productname">PostgreSQL</span> n'accepte pas les clauses
      <code class="literal">RETURNING CONTENT</code> et
      <code class="literal">RETURNING SEQUENCE</code>, les fonctions qui sont définies
      avec elles dans la spécification renvoient implicitement un contenu.
     </p></li></ul></div><p>
  </p><p>
   Cette section présente certaines des différences de résultat que vous
   pourriez rencontrer.
  </p></div>

### D\.3\.1\. Les requêtes sont limitées à XPath 1\.0 { id="FUNCTIONS-XML-LIMITS-XPATH1" }

<div class="pgContent"><p>
    Les fonctions spécifiques à <span class="productname">PostgreSQL</span>
    <code class="function">xpath()</code> et <code class="function">xpath_exists()</code>
    requêtent des documents XML en utilisant le langage XPath.
    <span class="productname">PostgreSQL</span> fournit également des variantes pour
    XPath uniquement des fonctions du standard <code class="function">XMLEXISTS</code>
    et <code class="function">XMLTABLE</code>, qui officiellement utilisent le langage
    XQuery. Pour toutes ces fonctions, <span class="productname">PostgreSQL</span>
    se repose sur la bibliothèque <span class="application">libxml2</span>,
    qui ne fournit que XPath 1.0.
   </p><p>
    Il y a une forte connexion entre le langage XQuery et XPath version 2.0 et
    supérieure : toute expression qui est syntaxiquement valide et s'exécute
    avec succès avec les deux produisent le même résultat (avec une exception
    mineure pour les expressions contenant des références de caractères
    numériques ou des références d'entités prédéfinies, que XQuery remplace
    par le caractère correspondant alors que XPath n'y touche pas). Mais il
    n'y a pas une telle connexion entre ces langages et XPath 1.0 ; c'était un
    précédent langage qui diffère sur de nombreux aspects.
   </p><p>
    Il y a deux catégories de limitations à garder à l'esprit : la restriction
    de XQuery à XPath pour les fonctions spécifiées dans le standard SQL ainsi
    que la restriction de XPath pour la version 1.0 à la fois pour le standard
    et pour les fonctions
    <span class="productname">PostgreSQL</span> spécifiques.
   </p></div>

#### D\.3\.1\.1\. Restriction de XQuery à XPath { id="FUNCTIONS-XML-LIMITS-XPATH1-XQUERY-RESTRICTION" }

<div class="pgContent"><p>
     Les fonctionnalités de XQuery allant au delà de XPath incluent :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
        Les expressions XQuery peuvent construire et retourner de nouveaux
        nœuds XML, en plus de toutes les valeurs XPath possibles. XPath peut
        créer et retourner des valeurs des types atomiques (nombres, chaînes
        et ainsi de suite), mais peuvent uniquement retourner des nœuds XML
        qui étaient déjà présents dans les documents fournis en entrées de
        l'expression.
       </p></li><li class="listitem"><p>
        XQuery dispose de concepts pour l'itération, tri et regroupement.
       </p></li><li class="listitem"><p>
        XQuery permet la déclaration et l'utilisation de fonctions locales.
       </p></li></ul></div><p>
    </p><p>
     Les versions récentes de XPath commencent à offrir des possibilités qui
     se chevauchent avec celle-ci (comme un <code class="function">for-each</code> de
     style fonctionnel, des fonctions anonymes et
     <code class="function">parse-xml</code> pour créer un nœud depuis une chaîne),
     mais ces fonctionnalités ne sont pas disponibles avant XPath 3.0.
    </p></div>

#### D\.3\.1\.2\. Restriction de XPath pour la version 1\.0 { id="XML-XPATH-1-SPECIFICS" }

<div class="pgContent"><p>
     Pour les développeurs familiers avec XQuery et XPath 2.0 ou plus, XPath
     1.0 présente un certain nombre de différences :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
        Le type fondamental d'une expression XQuery/XPath, la
        <code class="type">sequence</code>, qui peut contenir des nœuds XML, des valeurs
        atomiques ou les deux, n'existe pas dans XPath 1.0. Une expression 1.0
        peut uniquement produire des nœuds-ensemble (contenant zéro ou plus
        nœuds XML), ou une seule valeur atomique.
       </p></li><li class="listitem"><p>
        Contrairement à une séquence XQuery/XPath, qui peut contenir
        n'importe quel élément voulu dans n'importe quel ordre voulu, un
        nœud-ensemble XPath 1.0 n'a aucune garantie sur l'ordre et, comme
        n'importe quel ensemble, n'autorise pas de multiples occurrences d'un
        même élément.
        </p><div class="note"><h3 class="title">Note</h3><p>
          La bibliothèque <span class="application">libxml2</span> semble toujours
          retourner des nœud-ensembles à <span class="productname">PostgreSQL</span>
          avec leurs membres dans le même ordre relatif qu'ils avaient dans
          le document en entrée. Sa documentation ne valide pas ce
          comportement, et une expression XPath 1.0 ne peut pas le contrôler.
         </p></div><p>
       </p></li><li class="listitem"><p>
        Bien que XQuery/XPath fournisse tous les types définis dans XML Schema
        et de nombreux opérateurs et fonctions au dessus de ces types, XPath
        1.0 n'a que le nœud-ensemble et les trois types atomiques
        <code class="type">boolean</code>, <code class="type">double</code>, et <code class="type">string</code>.
       </p></li><li class="listitem"><p>
        XPath 1.0 n'a pas d'opérateur conditionnel. Une expression
        XQuery/XPath telle que <code class="literal">if ( hat ) then hat/@size else "no hat"</code>
        n'a pas d'équivalent avec XPath 1.0.
       </p></li><li class="listitem"><p>
        XPath 1.0 n'a pas d'opérateur de comparaison de tri pour les chaînes
        de caractère.
        <code class="literal">"cat" &lt; "dog"</code> et
        <code class="literal">"cat" &gt; "dog"</code> sont tous les deux faux, car
        chacun est une comparaison numérique de deux <code class="literal">NaN</code>s.
        En comparaison, <code class="literal">=</code> et <code class="literal">!=</code>
        comparent les chaînes en tant que chaînes.
       </p></li><li class="listitem"><p>
        XPath 1.0 brouille la distinction entre
        <em class="firstterm">value comparisons</em> et
        <em class="firstterm">general comparisons</em> tels que XQuery/XPath les
        définis. <code class="literal">sale/@hatsize = 7</code> et
        <code class="literal">sale/@customer = "alice"</code> sont tous les deux
        existentiellement des comparaisons quantifiées, vraies s'il y a au
        moins un <code class="literal">sale</code> avec la valeur donnée pour
        l'attribut, mais <code class="literal">sale/@taxable = false()</code> est
        une comparaison de valeur de la <em class="firstterm">valeur booléenne
         effective</em> d'un nœud-ensemble entier.
        C'est uniquement vrai si aucun <code class="literal">sale</code> n'a un attribut
        <code class="literal">taxable</code>.
       </p></li><li class="listitem"><p>
        Dans le modèle de données XQuery/XPath, un <em class="firstterm">nœud
         document</em> peut avoir soit une forme de document
        (c'est-à-dire exactement un élément de premier niveau, avec
        uniquement des commentaires et des instructions de traitement en
        dehors de celui-ci) ou une forme de contenu (avec ces contraintes
        relâchées). Son équivalent dans XPath 1.0, le
        <em class="firstterm">nœud racine</em>, ne peut être que dans une forme de
        document. C'est en partie la raison pour laquelle une valeur
        <code class="type">xml</code> passée comme objet de contexte à n'importe laquelle
        des fonctions <span class="productname">PostgreSQL</span> basée sur XPath
        doit être dans une forme de document.
       </p></li></ul></div><p>
    </p><p>
     Les différences mises en évidence ici ne représentent pas l'intégralité
     des différences. Avec XQuery et les versions 2.0 et supérieures de
     XPath, il y a un mode de compatibilité XPath 1.0, et les listes W3C de
     <a class="ulink" href="https://www.w3.org/TR/2010/REC-xpath-functions-20101214/#xpath1-compatibility" target="_top">changement de bibliothèques de fonction</a>
     et de
     <a class="ulink" href="https://www.w3.org/TR/xpath20/#id-backwards-compatibility" target="_top">changement du langage</a>
     appliqués dans ce mode offrent un compte rendu plus complet (mais
     toujours pas exhaustif) des différences. Le mode de compatibilité ne peut
     pas rendre les langages supérieurs exactement équivalents à XPath 1.0.
    </p></div>

#### D\.3\.1\.3\. Correspondances entre types de données et valeurs SQL et XML { id="FUNCTIONS-XML-LIMITS-CASTS" }

<div class="pgContent"><p>
     Avec SQL:2006 et ultérieur, les deux sens de conversion entre les types
     de données standard SQL et les types XML Schema sont précisément
     spécifiés. Cependant, les règles sont exprimées en utilisant les types et
     sémantiques de XQuery/XPath, et n'ont pas d'application directe pour les
     différents modèles de XPath 1.0.
    </p><p>
     Quand <span class="productname">PostgreSQL</span> fait correspondre des valeurs
     de données SQL vers XML (par exemple avec
     <code class="function">xmlelement</code>), ou XML vers SQL (par exemple comme les
     colonnes en sortie de <code class="function">xmltable</code>), à l'exception de
     quelques cas traités spécifiquement,
     <span class="productname">PostgreSQL</span> part simplement du principe que
     le type de données XML chaîne de caractère XPath 1.0 sera valide en tant
     que forme d'entrée texte du type de données SQL, et réciproquement.
     Cette règle a l'avantage d'être simple tout en produisant, pour de
     nombreux types de données, des résultats similaires aux correspondances
     spécifiées dans le standard.
    </p><p>
     Quand l'interopérabilité avec les autres systèmes est une préoccupation,
     pour certains types de données, il peut ne pas être nécessaire d'utiliser
     explicitement des fonctions de formatage de type de données (telles que
     celles dans <a class="xref" href="functions-formatting.html" title="9.8. Fonctions de formatage de type de données">Section 9.8</a>) pour produire les
     correspondances standard.
    </p></div>

### D\.3\.2\. Limites accidentelles de l'implémentation { id="FUNCTIONS-XML-LIMITS-POSTGRESQL" }

<div class="pgContent"><p>
    Cette section concerne les limites qui ne sont pas inhérentes à la
    bibliothèque
    <span class="application">libxml2</span>, mais qui s'appliquent à
    l'implémentation actuelle dans <span class="productname">PostgreSQL</span>.
   </p></div>

#### D\.3\.2\.1\. Seul le mécanisme de passage <code class="literal">BY VALUE</code> est supporté { id="FUNCTIONS-XML-LIMITS-POSTGRESQL-BY-VALUE-ONLY" }

<div class="pgContent"><p>
     Le standard SQL définit deux <em class="firstterm">mécanismes de passage</em>
     qui s'appliquent quand un argument XML est passé de SQL à une fonction
     XML ou en recevant un résultat : <code class="literal">BY REF</code>, pour lequel
     une valeur XML particulière retient son identité de nœud, et
     <code class="literal">BY VALUE</code>, pour lequel le contenu du XML est passé mais
     l'identité du nœud n'est pas préservée. Un mécanisme peut être spécifié
     avant une liste de paramètres, comme le mécanisme par défaut pour tous
     ceux-ci, ou après n'importe lequel des paramètres, pour surcharger le
     mécanisme par défaut.
    </p><p>
     Pour illustrer la différence, si
     <em class="replaceable"><code>x</code></em> est une valeur XML, ces deux requêtes dans
     un environnement SQL:2006 produiraient respectivement vrai et faux :

     </p></div>

```sql
SELECT XMLQUERY('$a is $b' PASSING BY REF x AS a, x AS b NULL ON EMPTY);
SELECT XMLQUERY('$a is $b' PASSING BY VALUE x AS a, x AS b NULL ON EMPTY);
     
```

<div class="pgContent"><p>
    </p><p>
     <span class="productname">PostgreSQL</span> acceptera
     <code class="literal">BY VALUE</code> ou <code class="literal">BY REF</code> dans une
     construction <code class="function">XMLEXISTS</code> ou
     <code class="function">XMLTABLE</code>, mais les ignorera. Le type de données
     <code class="type">xml</code> a une représentation sérialisée en chaîne de caractères,
     il n'y a donc pas d'identité de nœud à préserver, et le passage est dans
     les faits toujours <code class="literal">BY VALUE</code>.
    </p></div>

#### D\.3\.2\.2\. Impossibilité de passer des paramètres nommés aux requêtes { id="FUNCTIONS-XML-LIMITS-POSTGRESQL-NAMED-PARAMETERS" }

<div class="pgContent"><p>
     Le support des fonctions basées sur XPath supportent de passer un
     paramètre afin d'être utilisé comme l'item du contexte de l'expression
     XPath, mais ne supporte pas de passer des valeurs supplémentaires pour
     être disponibles dans l'expression comme paramètre nommés.
    </p></div>

#### D\.3\.2\.3\. Pas de type <code class="type">XML(SEQUENCE)</code> { id="FUNCTIONS-XML-LIMITS-POSTGRESQL-NO-XML-SEQUENCE" }

<div class="pgContent"><p>
     Le type de données<span class="productname">PostgreSQL</span> <code class="type">xml</code>
     ne peut contenir qu'une valeur dans une forme <code class="literal">DOCUMENT</code>
     ou <code class="literal">CONTENT</code>. Un item de contexte d'expression
     XQuery/XPath doit être un unique nœud XML ou une valeur
     atomique, mais XPath 1.0 le restreint en plus à n'être qu'un nœud XML, et
     n'a aucun type de nœud autorisant <code class="literal">CONTENT</code>. Le résultat
     est qu'un <code class="literal">DOCUMENT</code> formé comme il faut est la seule
     forme de valeur XML que <span class="productname">PostgreSQL</span> peut
     fournir à un item de contexte XPath.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="unsupported-features-sql-standard.html" title="D.2. Fonctionnalités non supportées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> D.2. Fonctionnalités non supportées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="features.html" title="Annexe D. Conformité SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xml-limits-conformance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="release.html" title="Annexe E. Notes de version">Annexe E. Notes de version <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/xml-limits-conformance.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/features.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
