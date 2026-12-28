---
title: "24.2. Support des collations"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="charset.html">Localisation</a></span> » <span class="breadcrumb-node">Support des collations</span><div class="supported-versions">Supported Versions: <a href="../18/collation.html">18</a> / <a href="../17/collation.html">17</a> / <a href="../16/collation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="locale.html" title="24.1. Support des locales"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 24.1. Support des locales</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="charset.html" title="Chapitre 24. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/collation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="multibyte.html" title="24.3. Support des jeux de caractères">24.3. Support des jeux de caractères <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 24\.2\. Support des collations { id="COLLATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="collation.html#id-1.6.11.4.4">24.2.1. Concepts</a></span></dt><dt><span class="sect2"><a href="collation.html#COLLATION-MANAGING">24.2.2. Gestion des collations</a></span></dt></dl></div><a id="id-1.6.11.4.2" class="indexterm"></a><p>
   Cette fonctionnalité permet de définir par colonne, ou pour chaque requête,
   la collation utilisée pour déterminer l'ordre de tri et le classement des
   caractères.
   Elle permet de lever la restriction sur les paramètres
   <code class="symbol">LC_COLLATE</code> et <code class="symbol">LC_CTYPE</code> d'une base de
   données, qui ne pouvaient pas être modifiés après sa création.
</p></div>

### 24\.2\.1\. Concepts { id="id-1.6.11.4.4" }

<div class="pgContent"><p>
    Conceptuellement, toute expression d'un type de donnée supportant les
    collations a une collation. (Les types de données intégrés supportant les
    collations sont <code class="type">text</code>, <code class="type">varchar</code>, et
    <code class="type">char</code>. Les types de données définis par l'utilisateur peuvent
    aussi être marqués comme supportant les collations.  Bien entendu, un
    <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaine</a></em></a> défini sur un type
    de données supportant les collations les supporte aussi.) Si l'expression
    est une référence de colonne, la collation de l'expression est déterminée
    par la collation de la colonne. Si l'expression est une constante, la
    collation sera celle par défaut du type de la constante. La collation d'une
    expression plus complexe est déterminée à partir des différentes collations
    de ses entrées, comme cela est décrit ci-dessous.
   </p><p>
    Une expression peut prendre la collation par défaut, <span class="quote">« <span class="quote">default</span> »</span>,
    c'est-à-dire la collation définie au niveau de la base de données. Il est
    possible que la collation d'une expression soit indéterminée. Dans un tel
    cas, les tris et les autres opérations ayant besoin de connaître la
    collation vont échouer.
   </p><p>
    Lorsque la base de données doit réaliser un tri ou classement de caractères,
    elle utilise la collation de l'expression entrée. Ce cas se présentera, par
    exemple, avec des clauses <code class="literal">ORDER BY</code>, ou des appels à des
    fonctions ou opérateurs tels que <code class="literal">&lt;</code>.  La collation à
    appliquer à une clause <code class="literal">ORDER BY</code> est simplement la
    collation de la clé de tri. La collation à appliquer pour l'appel à une
    fonction ou à un opérateur est dérivée des arguments, comme décrit plus bas.
    En plus de s'appliquer aux opérateurs de comparaison, les collations sont
    également prises en compte par les fonctions qui convertissent entre
    minuscules et majuscules, comme <code class="function">lower</code>,
    <code class="function">upper</code> et <code class="function">initcap</code>, par les
    opérateurs de correspondance de motifs, et par <code class="function">to_char</code>
    et les fonctions affiliées.
   </p><p>
    Pour un appel à une fonction ou un opérateur, la collation dérivée des
    collations des arguments est utilisée à l'exécution de l'opération. Si le
    type du résultat de la fonction ou de l'opérateur supporte les collations,
    alors cette collation est utilisée dès l'analyse en tant que la collation de
    la fonction ou de l'opérateur, au cas où une expression voisine
    nécessiterait de la connaître.
   </p><p>
    Le <em class="firstterm">calcul de la collation</em> d'une expression est
    réalisé implicitement ou explicitement. Cette distinction affecte la façon
    dont les collations sont combinées entre elles quand plusieurs collations
    différentes apparaissent dans une expression.  Une dérivation explicite
    utilise la clause <code class="literal">COLLATE</code> ; dans tous les autres
    cas, la dérivation de collation est implicite. Les règles suivantes
    s'appliquent lorsque plusieurs collations doivent être utilisée en même
    temps, par exemple dans un appel à une fonction :

    </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
       Si une expression en entrée porte une dérivation de collation explicite,
       alors toutes les collations explicitement dérivées des autres expressions
       en entrée doivent être identiques, sinon une erreur est levée.  Si une
       collation explicitement dérivée est présente, elle est le résultat de la
       combinaison des collations.
      </p></li><li class="listitem"><p>
       Dans les autres cas, toutes les expressions en entrée doivent avoir la
       même collation, qu'elle soit implicitement dérivée, ou celle par défaut.
       Si est présente une collation autre que celle par défaut, alors elle est
       aussi le résultat de la combinaison des collations. Sinon, le résultat
       correspond à la collation par défaut.
      </p></li><li class="listitem"><p>
       S'il existe, parmi les expressions en entrée, des collations implicites,
       qui ne sont pas celles par défaut, et qui entrent en conflit, alors la
       combinaison ne peut aboutir qu'à une collation indéterminée. Ce n'est pas
       une erreur, sauf si la fonction appelée requiert une application de la
       collation. Dans ce cas, une erreur est renvoyée lors de l'exécution.
      </p></li></ol></div><p>

    Par exemple, considérez la table définie de la façon suivante:
</p></div>

```sql
CREATE TABLE test1 (
    a text COLLATE "de_DE",
    b text COLLATE "es_ES",
    ...
);
    
```

<div class="pgContent"><p>

    Ensuite, dans la requête
    </p></div>

```sql
SELECT a < 'foo' FROM test1;
    
```

<div class="pgContent"><p>
    la comparaison <code class="literal">&lt;</code> est réalisée selon
    les règles de la locale <code class="literal">de_DE</code>, car l'expression
    combine une collation dérivée implicitement avec la collation par défaut.
    Mais, dans la requête
    </p></div>

```sql
	SELECT a < ('foo' COLLATE "fr_FR") FROM test1;
	
```

<div class="pgContent"><p>
	la comparaison est effectuée en utilisant les règles de la locale <code class="literal">fr_FR</code>,
	parce que l'utilisation explicite de cette locale prévaut sur la locale
	implicite.
	De plus, avec la requête
	</p></div>

```sql
	SELECT a < b FROM test1;
	
```

<div class="pgContent"><p>
	l'analyseur ne dispose pas des éléments pour déterminer quelle collation
	employer, car les collations des colonnes <code class="structfield">a</code> et <code class="structfield">b</code>
	sont différentes. Comme l'opérateur <code class="literal">&lt;</code> a besoin de savoir
	la locale à utiliser, on obtiendra une erreur. Elle peut être résolue
	en attachant une déclaration de collation explicite à l'une ou l'autre des expressions
	d'entrées, soit :
</p></div>

```sql
	SELECT a < b COLLATE "de_DE" FROM test1;
    
```

<div class="pgContent"><p>
    ou de manière équivalente
    </p></div>

```sql
	SELECT a COLLATE "de_DE" < b FROM test1;
    
```

<div class="pgContent"><p>

    Toutefois, dans ce cas suivant, structurellement similaire,
    </p></div>

```sql
SELECT a || b FROM test1;
    
```

<div class="pgContent"><p>
    il n'y aura pas d'erreur, car l'opérateur <code class="literal">||</code> ne tient
    pas compte des collations : son résultat sera le même quelle qu'elle soit.
   </p><p>
    La collation assignée à une fonction ou à une combinaison d'un
    opérateur avec ses expressions d'entrées s'applique également au résultat
    de la fonction ou de l'opérateur, si le résultat est d'un type supportant les collations.
    Ainsi, dans la requête
    </p></div>

```sql
	SELECT * FROM test1 ORDER BY a || 'foo';
	
```

<div class="pgContent"><p>
	le tri sera réalisé en fonction des règles de la locale <code class="literal">de_DE</code>.
	Mais cette requête :
</p></div>

```sql
SELECT * FROM test1 ORDER BY a || b;
    
```

<div class="pgContent"><p>
    retournera une erreur car, bien que l'opérateur <code class="literal">||</code> ne tienne pas
    compte des collations de ses expressions, la clause <code class="literal">ORDER BY</code>, elle, en tient
    compte. Comme précédemment, ce conflit peut être résolu par l'emploi d'une
    déclaration explicite de la collation :
    </p></div>

```sql
SELECT * FROM test1 ORDER BY a || b COLLATE "fr_FR";
    
```

<div class="pgContent"><p>
   </p></div>

### 24\.2\.2\. Gestion des collations { id="COLLATION-MANAGING" }

<div class="pgContent"><p>
    Une collation est un objet du catalogue SQL qui associe un nom SQL à une
    locale fournie par les bibliothèques installées sur le système. Une
    définition de collation a un <em class="firstterm">fournisseur</em>, qui
    spécifie quelle bibliothèque fournit les données locales. L'un des
    fournisseurs standards est <code class="literal">libc</code>, qui utilise les locales
    fournies par la bibliothèque C du système. Ce sont les locales utilisées par
    la plupart des outils du système. Un autre fournisseur est
    <code class="literal">icu</code>, qui utilise la bibliothèque externe
    ICU<a id="id-1.6.11.4.5.2.4" class="indexterm"></a>. Les locales ICU ne peuvent
    être utilisées que si le support d'ICU a été configuré lors de la
    compilation de PostgreSQL.
   </p><p>
    Un objet de type collation fourni par la <code class="literal">libc</code> pointe sur
    une combinaison de paramètres <code class="symbol">LC_COLLATE</code> et
    <code class="symbol">LC_CTYPE</code>, comme acceptés par l'appel système
    <code class="literal">setlocale()</code>.
    (Comme le nom le suggère, le principal objectif d'une collation est de
    positionner <code class="symbol">LC_COLLATE</code>, qui contrôle l'ordre de tri.
    Dans la pratique, il est très rarement nécessaire de définir un
    paramètre <code class="symbol">LC_CTYPE</code> différent de
    <code class="symbol">LC_COLLATE</code>. Il est donc plus facile de
    regrouper ces deux paramètres dans un même concept, que de créer
    une infrastructure différente simplement pour pouvoir positionner
    <code class="symbol">LC_CTYPE</code> pour chaque expression.) De la même façon, une
    collation <code class="literal">libc</code> est liée à un encodage de jeu de caractère (voir <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a>).
    Le même nom de collation peut exister pour différents encodages.
   </p><p>
    Un objet de type collation fourni par <code class="literal">icu</code> pointe sur un collateur nommé
    fourni par la bibliothèque ICU. ICU ne permet pas de séparer
    <span class="quote">« <span class="quote">collate</span> »</span> et <span class="quote">« <span class="quote">ctype</span> »</span>, ils sont donc
    toujours les mêmes. De même, les collations ICU sont indépendantes de
    l'encodage ; il n'y a donc toujours qu'une seule collation ICU pour un nom donné dans une
    base de données.
   </p></div>

#### 24\.2\.2\.1\. Collations standard { id="id-1.6.11.4.5.5" }

<div class="pgContent"><p>
     Les collations nommées <code class="literal">default</code>, <code class="literal">C</code>, et <code class="literal">POSIX</code>
     sont disponibles sur toutes les plateformes. Des collations complémentaires peuvent
     être disponibles, ou non, en fonction du support au niveau du système d'exploitation.
     La collation <code class="literal">default</code> utilise les valeurs de
     <code class="symbol">LC_COLLATE</code> et <code class="symbol">LC_CTYPE</code>
     définies à la création de la base de données. Les collations <code class="literal">C</code> et
     <code class="literal">POSIX</code> spécifient toutes deux le comportement <span class="quote">« <span class="quote">C traditionnel</span> »</span>,
     dans lequel seuls les caractères ASCII de <span class="quote">« <span class="quote"><code class="literal">A</code></span> »</span> à
     <span class="quote">« <span class="quote"><code class="literal">Z</code></span> »</span> sont considérés comme des lettres, et les tris sont
     ordonnés strictement par valeur de l'octet du code caractère.
    </p><p>
     En complément, la collation du standard SQL, nommée <code class="literal">ucs_basic</code>,
     est disponible avec l'encodage <code class="literal">UTF8</code>. Elle est équivalente
     à <code class="literal">C</code>, et trie les données par le point de code Unicode.
    </p></div>

#### 24\.2\.2\.2\. Collations prédéfinies { id="id-1.6.11.4.5.6" }

<div class="pgContent"><p>
     Si le système d'exploitation permet de supporter plusieurs
     locales dans un même programme (fonction <code class="function">newlocale</code> et fonctions conjointes),
     ou si le support d'ICU est configuré, alors
     <code class="command">initdb</code> peuplera le catalogue système <code class="literal">pg_collation</code>
     avec toutes les locales trouvées sur le système d'exploitation
     lors de l'initialisation de l'instance.
    </p><p>
     Pour inspecter les locales actuellement disponibles, utilisez la requête <code class="literal">SELECT
      * FROM pg_collation</code>, ou la commande <code class="command">\dOS+</code>
     dans <span class="application">psql</span>.
    </p></div>

##### 24\.2\.2\.2\.1\. Collations libc { id="id-1.6.11.4.5.6.4" }

<div class="pgContent"><p>
      Par exemple, le système
      d'exploitation peut fournir une locale appelée <code class="literal">de_DE.utf8</code>.
      <code class="command">initdb</code> créera alors une collation nommée
      <code class="literal">de_DE.utf8</code> pour le jeu de caractère <code class="literal">UTF8</code>,
      pour laquelle <code class="symbol">LC_COLLATE</code> et <code class="symbol">LC_CTYPE</code> seront
      positionnés à <code class="literal">de_DE.utf8</code>.
      Il créera aussi une collation avec un nom amputé de l'étiquette <code class="literal">.utf8</code>.
      Ainsi, vous pourrez utiliser cette collation sous le nom <code class="literal">de_DE</code>,
      plus facile à écrire, et moins dépendant du jeu
      de caractères. Néanmoins, notez que l'ensemble initial des noms de collation
      <code class="command">initdb</code> est dépendant de la plateforme.
     </p><p>
      Le jeu de collation par défaut fourni par <code class="literal">libc</code> pointe
      directement vers les locales installées sur le système, qui peuvent être
      listées avec la commande <code class="literal">locale -a</code>. Dans le cas
      où l'on a besoin d'une collation <code class="literal">libc</code> avec des valeurs
      <code class="symbol">LC_COLLATE</code> et <code class="symbol">LC_CTYPE</code> différentes, ou si de nouvelles
      locales sont installées sur le système après l'initialisation de la base de données,
      une nouvelle collation peut être créée par
      la commande <a class="xref" href="sql-createcollation.html" title="CREATE COLLATION"><span class="refentrytitle">CREATE COLLATION</span></a>. On peut aussi importer
      en masse de nouvelles locales du système d'exploitation avec
      la fonction <a class="link" href="functions-admin.html#FUNCTIONS-ADMIN-COLLATION" title="Tableau 9.96. Fonctions de gestion des collations"><code class="function">pg_import_system_collations()</code></a>.
     </p><p>
      Dans une même base de données, seules les collations qui utilisent le
      jeu de caractères de la base de données sont prises en compte. Les autres
      entrées de <code class="literal">pg_collation</code> sont ignorées. Ainsi,
      une collation au nom tronqué, comme <code class="literal">de_DE</code>,
      peut être considérée unique au sein d'une base,
      bien qu'elle ne le soit pas globalement.
      L'utilisation de collations au nom tronqué est d'ailleurs
      recommandée : ce sera une chose de moins à changer si vous avez besoin
      de changer le jeu de caractères de la base de données. Notez toutefois que
      les collations <code class="literal">default</code>, <code class="literal">C</code>, et
      <code class="literal">POSIX</code> peuvent être utilisées sans se soucier de
      l'encodage de la base de données.
     </p><p>
      <span class="productname">PostgreSQL</span> considère les collations comme des
      objets distincts et incompatibles entre eux, même si elles possèdent des
      propriétés identiques. Ainsi, par exemple,
      </p></div>

```sql
SELECT a COLLATE "C" < b COLLATE "POSIX" FROM test1;
      
```

<div class="pgContent"><p>
      va afficher une erreur alors que les collations <code class="literal">C</code> et
      <code class="literal">POSIX</code> possèdent des propriétés strictement identiques. Il n'est
      donc pas recommandé de mélanger des collations dont le nom est complet
      avec des collations dont le nom l'est pas.
     </p></div>

##### 24\.2\.2\.2\.2\. Collations ICU { id="id-1.6.11.4.5.6.5" }

<div class="pgContent"><p>
      Avec ICU, il n'est pas raisonnable d'énumérer tous les noms de locales
      possibles. ICU utilise un système de nommage particulier pour les
      locales, mais il y a plus de façons de nommer une locale qu'il n'y en a
      réellement de distinctes. <code class="command">initdb</code>
      utilise les API d'ICU pour extraire un jeu de locales distinctes, afin de
      peupler le jeu initial de collations. Les collations fournies par ICU sont
      créées dans l'environnement SQL avec des noms suivant le format d'étiquettes
      
      de langues BCP 47, plus une extension d'<span class="quote">« <span class="quote">utilisation privée</span> »</span>
      <code class="literal">-x-icu</code>, ajoutée pour les distinguer des locales de libc.
     </p><p>
      Voici quelques exemples de collations pouvant être créées :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">de-x-icu</code></span></dt><dd><p>Collation allemande, variante par défaut</p></dd><dt><span class="term"><code class="literal">de-AT-x-icu</code></span></dt><dd><p>Collation allemande pour l'Autriche, variante par défaut</p><p>
          (Il y a aussi, par exemple, <code class="literal">de-DE-x-icu</code> ou
          <code class="literal">de-CH-x-icu</code> mais, au moment de l'écriture de ces lignes,
          elles sont équivalentes à <code class="literal">de-x-icu</code>.)
         </p></dd><dt><span class="term"><code class="literal">und-x-icu</code> (pour <span class="quote">« <span class="quote">undefined</span> »</span>)</span></dt><dd><p>
          Collation <span class="quote">« <span class="quote">racine</span> »</span> ICU. Utilisez ceci pour avoir un ordre de tri
          raisonnable et linguistiquement agnostique.
         </p></dd></dl></div><p>
     </p><p>
      Certains encodages (les moins fréquemment utilisés) ne sont pas
      supportés par ICU. Si c'est le cas pour l'encodage de la base de données,
      les enregistrements de collations ICU dans <code class="literal">pg_collation</code>
      sont ignorés. Tenter d'en utiliser un renverra une erreur du type
      <span class="quote">« <span class="quote">collation "de-x-icu" for encoding "WIN874" does not exist</span> »</span>.
     </p></div>

#### 24\.2\.2\.3\. Créer de nouveaux objets de collation { id="COLLATION-CREATE" }

<div class="pgContent"><p>
     Si les collations standards et prédéfinies ne sont pas suffisantes, les
     utilisateurs peuvent créer leur propres objets de collation en utilisant la
     commande SQL <a class="xref" href="sql-createcollation.html" title="CREATE COLLATION"><span class="refentrytitle">CREATE COLLATION</span></a>.
    </p><p>
     Les collations standards et prédéfinies sont dans le schéma
     <code class="literal">pg_catalog</code>, comme tous les objets prédéfinis. Les
     collations définies par les utilisateurs doivent être créées dans des
     schémas utilisateurs. Ceci assure qu'elles seront sauvegardées par
     <code class="command">pg_dump</code>.
    </p></div>

##### 24\.2\.2\.3\.1\. Collations libc { id="id-1.6.11.4.5.7.4" }

<div class="pgContent"><p>
      Les nouvelles collations libc peuvent être créées ainsi :
      </p></div>

```sql
CREATE COLLATION german (provider = libc, locale = 'de_DE');
      
```

<div class="pgContent"><p>
      Les valeurs exactes de la clause <code class="literal">locale</code>
      acceptées par cette commande dépendent du système
      d'exploitation. Sur les systèmes Unix, la commande <code class="literal">locale
       -a</code> affichera une liste.
     </p><p>
      Comme les collations libc prédéfinies incluent déjà toutes les collations
      définies dans le système d'exploitation au moment de l'initialisation de
      l'instance, il n'est pas souvent nécessaire d'en créer de nouvelles.
      Des raisons possibles sont l'utilisation d'un autre système
      de nommage (auquel cas, voir aussi <a class="xref" href="collation.html#COLLATION-COPY" title="24.2.2.3.3. Copier les collations">Section 24.2.2.3.3</a>), ou
      une mise à jour du système d'exploitation pour fournir les définitions
      des nouvelles locales (auquel cas, voir aussi <a class="link" href="functions-admin.html#FUNCTIONS-ADMIN-COLLATION" title="Tableau 9.96. Fonctions de gestion des collations"><code class="function">pg_import_system_collations()</code></a>).
     </p></div>

##### 24\.2\.2\.3\.2\. Collations ICU { id="id-1.6.11.4.5.7.5" }

<div class="pgContent"><p>
      ICU permet la personnalisation des collations en dehors de l'ensemble
      pré-enregistré langue/pays, préchargé par <code class="command">initdb</code>. Les
      utilisateurs sont encouragés à définir leur propres objets de collation
      pour adapter le comportement du tri à leurs besoins.
      Voir <a class="ulink" href="https://unicode-org.github.io/icu/userguide/locale/" target="_top">https://unicode-org.github.io/icu/userguide/locale/</a>
      et <a class="ulink" href="https://unicode-org.github.io/icu/userguide/collation/api.html" target="_top">https://unicode-org.github.io/icu/userguide/collation/api.html</a>
      pour plus d'informations sur le nommage des locales ICU. L'ensemble des
      noms et attributs acceptables dépend de la version ICU précise.
     </p><p>
      Voici quelques exemples :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">CREATE COLLATION "de-u-co-phonebk-x-icu" (provider = icu, locale = 'de-u-co-phonebk');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION "de-u-co-phonebk-x-icu" (provider = icu, locale = 'de@collation=phonebook');</code></span></dt><dd><p>Collationnement allemand avec le type de collationnement d'un
          carnet d'adresses</p><p>
          Le premier exemple sélectionne la locale ICU en utilisant une
          <span class="quote">« <span class="quote">étiquette de langue</span> »</span> d'après BCP 47. Le deuxième exemple
          utilise la syntaxe de locale traditionnelle spécifique à ICU. La
          préférence va au premier style, mais il n'est pas supporté par les
          anciennes versions d'ICU.
         </p><p>
          Notez que, dans l'environnement SQL, vous pouvez nommer les objets de
          collation comme vous le voulez. Dans cet exemple, nous suivons le
          style de nommage que les collations prédéfinies utilisent, qui suit
          lui-même BCP 47, mais ce n'est pas obligatoire pour les collations définies
          par l'utilisateur.
         </p></dd><dt><span class="term"><code class="literal">CREATE COLLATION "und-u-co-emoji-x-icu" (provider = icu, locale = 'und-u-co-emoji');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION "und-u-co-emoji-x-icu" (provider = icu, locale = '@collation=emoji');</code></span></dt><dd><p>
          Collationnement racine avec un type de collationnement Emoji, d'après
          l'Unicode Technical Standard #51
         </p><p>
          Observez comment, dans le système de nommage traditionnel des locales
          ICU, la locale racine est sélectionnée par une chaîne vide.
         </p></dd><dt><span class="term"><code class="literal">CREATE COLLATION latinlast (provider = icu, locale = 'en-u-kr-grek-latn');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION latinlast (provider = icu, locale = 'en@colReorder=grek-latn');</code></span></dt><dd><p>
          Trie les lettres grecques avant les lettres latines. (Par défaut, le
          latin est avant le grec.)
         </p></dd><dt><span class="term"><code class="literal">CREATE COLLATION upperfirst (provider = icu, locale = 'en-u-kf-upper');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION upperfirst (provider = icu, locale = 'en@colCaseFirst=upper');</code></span></dt><dd><p>
          Trie les lettres majuscules avant les lettres minuscules. (La valeur
          par défaut est les minuscules avant).
         </p></dd><dt><span class="term"><code class="literal">CREATE COLLATION special (provider = icu, locale = 'en-u-kf-upper-kr-grek-latn');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION special (provider = icu, locale = 'en@colCaseFirst=upper;colReorder=grek-latn');</code></span></dt><dd><p>
          Combine ces deux options.
         </p></dd><dt><span class="term"><code class="literal">CREATE COLLATION numeric (provider = icu, locale = 'en-u-kn-true');</code><br /></span><span class="term"><code class="literal">CREATE COLLATION numeric (provider = icu, locale = 'en@colNumeric=yes');</code></span></dt><dd><p>
          Ordre numérique, trie les séquences de chiffres par leur valeur
          numérique. Par exemple : <code class="literal">A-21</code> &lt;
          <code class="literal">A-123</code> (aussi connu sous le nom de tri naturel).
         </p></dd></dl></div><p>

      Voir <a class="ulink" href="https://www.unicode.org/reports/tr35/tr35-collation.html" target="_top">Unicode
       Technical Standard #35</a> et <a class="ulink" href="https://www.rfc-editor.org/info/bcp47" target="_top">BCP 47</a> pour les détails.
      La liste des types de collationnement possibles (sous-ensemble
      <code class="literal">co</code>) peut être trouvée dans le <a class="ulink" href="https://github.com/unicode-org/cldr/blob/master/common/bcp47/collation.xml" target="_top">dépôt
       CLDR</a>.
     </p><p>
      Notez qu'alors que, si ce système permet la création de collations qui
      <span class="quote">« <span class="quote">ignorent la casse</span> »</span> ou <span class="quote">« <span class="quote">ignorent les accents</span> »</span> ou
      quelque chose de similaire (en utilisant la clé <code class="literal">ks</code>),
      pour que ces collations se comportent d'une manière réellement insensible
      à la casse ou aux accents, elles doivent aussi être déclarées comme
      non <em class="firstterm">déterministes</em> dans
      <code class="command">CREATE COLLATION</code>;
      voir <a class="xref" href="collation.html#COLLATION-NONDETERMINISTIC" title="24.2.2.4. Collations non déterministes">Section 24.2.2.4</a>.
      Sinon, les chaînes qui sont considérées comme égales d'après
      la collation, mais non équivalentes au niveau des octets seront
      triées en fonction des valeurs de leurs octets.
     </p><div class="note"><h3 class="title">Note</h3><p>
       De par sa conception, ICU acceptera pratiquement
       n'importe quelle chaîne comme nom de locale,
       et la fera correspondre à la locale la plus proche qu'il peut fournir, en
       utilisant la procédure de « fallback » décrite dans sa documentation. De ce
       
       fait, il n'y aura pas de retour direct si la spécification d'une
       collation est composée avec des fonctionnalités que
       l'installation ICU donnée ne supporte pas. Il est donc recommandé de
       créer des cas de tests au niveau applicatif pour vérifier que les
       définitions de collations satisfont les besoins.
      </p></div></div>

##### 24\.2\.2\.3\.3\. Copier les collations { id="COLLATION-COPY" }

<div class="pgContent"><p>
      La commande <a class="xref" href="sql-createcollation.html" title="CREATE COLLATION"><span class="refentrytitle">CREATE COLLATION</span></a> peut également être utilisée pour
      créer une nouvelle collation depuis une collation existante, ce qui peut être utile
      pour utiliser une collation indépendante du système dans
      les applications, de créer des noms compatibles, ou d'utiliser une collation fournie par ICU
      avec un nom plus lisible. Par exemple :
      </p></div>

```sql
CREATE COLLATION german FROM "de_DE";
CREATE COLLATION french FROM "fr-x-icu";
      
```

<div class="pgContent"><p>
     </p></div>

#### 24\.2\.2\.4\. Collations non déterministes { id="COLLATION-NONDETERMINISTIC" }

<div class="pgContent"><p>
     Une collation est soit <em class="firstterm">déterministe</em>, soit
     <em class="firstterm">non déterministe</em>. Une collation déterministe utilise
     des comparaisons déterministes, ce qui signifie qu'elle considère les chaînes
     de caractères comme égales seulement si elles sont constituées des mêmes
     séquences d'octets. Les comparaisons non déterministes peuvent considérer
     des chaînes comme égales même si elles sont constituées d'octets différents.
     Les cas d'usage typiques comprennent des comparaisons insensibles à la casse,
     ou insensibles aux accents, de même que la comparaison de chaînes
     dans différentes formes normales Unicode. C'est au fournisseur de collation
     d'implémenter de telles comparaisons insensibles ; le drapeau
     donnant la collation comme déterministe n'indique que si les chaînes égales
     doivent être départagées ou non par une comparaison au niveau de l'octet.
     Voir aussi <a class="ulink" href="https://www.unicode.org/reports/tr10" target="_top">Unicode Technical
     Standard 10</a> pour plus d'information sur la terminologie.
    </p><p>
     Pour créer une collation non déterministe, spécifiez la propriété
     <code class="literal">deterministic = false</code> à <code class="command">CREATE
      COLLATION</code>, par exemple:
     </p></div>

```sql
CREATE COLLATION ndcoll (provider = icu, locale = 'und', deterministic = false);
     
```

<div class="pgContent"><p>
     Cet exemple utiliserait la collation Unicode standard d'une manière
     non déterministe. En particulier, elle permettrait à des chaînes
     exprimées dans différentes formes normales d'être comparées correctement.
     D'autres exemples plus intéressants utilisent les facultés de personnalisation
     d'ICU expliquées ci-dessus.

     Par exemple :
     </p></div>

```sql
CREATE COLLATION case_insensitive (provider = icu, locale = 'und-u-ks-level2', deterministic = false);
CREATE COLLATION ignore_accents (provider = icu, locale = 'und-u-ks-level1-kc-true', deterministic = false);
     
```

<div class="pgContent"><p>
    </p><p>
     Toutes les collations standards et prédéfinies sont déterministes, et
     toutes les collations définies par les utilisateurs sont déterministes
     par défaut.
     Bien que les collations non déterministes aient un comportement plus
     <span class="quote">« <span class="quote">correct</span> »</span>, particulièrement considérant la puissance
     d'Unicode et ses nombreux cas spécifiques, elles ont aussi quelques
     inconvénients.
     D'abord, leur utilisation génère une pénalité de performance.
     Il est à noter en particulier qu'un B-tree ne peut pas utiliser
     la déduplication dans les index utilisant une collation non déterministe.
     Par ailleurs, certaines opérations ne sont pas possibles avec des
     collations non déterministes, comme la recherche par motif.
     Par conséquent, elles ne devraient être utilisées que dans les cas
     où elles sont spécifiquement désirables.
    </p><div class="tip"><h3 class="title">Astuce</h3><p>
      Pour gérer du texte sous différentes formes de normalisation Unicode, il
      est possible d'utiliser les fonctions ou expressions
      <code class="function">normalize</code> et <code class="literal">is normalized</code> pour
      prétraiter ou contrôler les chaînes de caractères, au lieu d'utiliser des
      collations non déterministes. Il y a des avantages et inconvénients différents
      à chaque approche.
     </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="locale.html" title="24.1. Support des locales"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 24.1. Support des locales</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="charset.html" title="Chapitre 24. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/collation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="multibyte.html" title="24.3. Support des jeux de caractères">24.3. Support des jeux de caractères <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/collation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/charset.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
