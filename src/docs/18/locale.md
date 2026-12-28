---
title: "23.1. Support des locales"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="charset.html">Localisation</a></span> » <span class="breadcrumb-node">Support des locales</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/locale.html">17</a> / <a href="../16/locale.html">16</a> / <a href="../15/locale.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="charset.html" title="Chapitre 23. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 23. Localisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="charset.html" title="Chapitre 23. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/locale.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="collation.html" title="23.2. Support des collations">23.2. Support des collations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 23\.1\. Support des locales { id="LOCALE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="locale.html#LOCALE-OVERVIEW">23.1.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-BEHAVIOR">23.1.2. Comportement</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-SELECTING-LOCALES">23.1.3. Sélectionner les locales</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-PROVIDERS">23.1.4. Fournisseurs de locale</a></span></dt><dt><span class="sect2"><a href="locale.html#ICU-LOCALES">23.1.5. Locales ICU</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-PROBLEMS">23.1.6. Problèmes</a></span></dt></dl></div><a id="id-1.6.10.3.2" class="indexterm"></a><p>
   Le support des <em class="firstterm">locales</em> fait référence à une application
   respectant les préférences culturelles portant sur les alphabets,
   le tri, le format des nombres, etc. <span class="productname">PostgreSQL</span> utilise
   les outils C et <acronym class="acronym">POSIX</acronym> du standard
   ISO fournis par le système d'exploitation du serveur. Pour plus d'informations,
   consulter la documentation du système.
  </p></div>

### 23\.1\.1\. Aperçu { id="LOCALE-OVERVIEW" }

<div class="pgContent"><p>
    Le support des locales est configuré automatiquement lorsqu'une instance de
    base de données est créée avec <code class="command">initdb</code>.
    <code class="command">initdb</code> initialise l'instance avec la valeur de
    locale de son environnement d'exécution par défaut. Si le système est
    déjà paramétré pour utiliser la locale souhaitée pour le cluster, il n'y
    a donc rien d'autre à faire. Si l'on désire une locale différente, ou
    si celle du serveur n'est pas connue avec certitude, il
    est possible d'indiquer à <code class="command">initdb</code> la locale
    à l'aide de l'option <code class="option">--locale</code>.
    Par exemple :
    </p><pre class="screen">initdb --locale=sv_SE</pre><p>
   </p><p>
    Cet exemple pour les systèmes Unix positionne la locale au suédois
    (<code class="literal">sv</code>), tel que parlé en
    Suède (<code class="literal">SE</code>). Parmi les autres possibilités, on peut
    inclure <code class="literal">en_US</code> (l'anglais américain) ou
    <code class="literal">fr_CA</code> (français canadien). Si plusieurs ensembles de
    caractères peuvent être utilisés pour une locale, alors les spécifications
    peuvent prendre la forme <em class="replaceable"><code>langage_territoire.codeset</code></em>.
    Par exemple, <code class="literal">fr_BE.UTF-8</code> représente la langue française,
    telle qu'elle est parlée en Belgique (BE), avec un encodage
    <acronym class="acronym">UTF-8</acronym>.
   </p><p>
    Les locales
    disponibles et leurs noms dépendent de l'éditeur du système d'exploitation
    et de ce qui est installé. Sur la plupart des systèmes Unix, la commande
    <code class="literal">locale -a</code> fournit la liste des locales disponibles.
    Windows utilise des noms de locale plus verbeux, comme
    <code class="literal">German_Germany</code> ou <code class="literal">Swedish_Sweden.1252</code>,
    mais le principe est le même.
   </p><p>
    Il est parfois utile de mélanger les règles de plusieurs
    locales, par exemple d'utiliser les règles de tri anglais avec des messages en
    espagnol. Pour cela, des sous-catégories de locales existent
    qui ne contrôlent que certains aspects des règles de localisation :

    </p><div class="informaltable"><table class="informaltable" border="1"><colgroup><col /><col /></colgroup><tbody><tr><td><code class="envar">LC_COLLATE</code></td><td>Ordre de tri des chaînes de caractères</td></tr><tr><td><code class="envar">LC_CTYPE</code></td><td>Classification de caractères (Qu'est-ce qu'une lettre ?
         Et la majuscule équivalente ?)</td></tr><tr><td><code class="envar">LC_MESSAGES</code></td><td>Langue des messages</td></tr><tr><td><code class="envar">LC_MONETARY</code></td><td>Formatage des valeurs monétaires</td></tr><tr><td><code class="envar">LC_NUMERIC</code></td><td>Formatage des nombres</td></tr><tr><td><code class="envar">LC_TIME</code></td><td>Formatage des dates et heures</td></tr></tbody></table></div><p>

    Les noms des catégories se traduisent en ceux des options
    d'<code class="command">initdb</code> pour surcharger
    le choix de locale d'une catégorie donnée. Par exemple, pour utiliser
    la locale français canadien, mais avec des règles américaines de
    formatage monétaire, utilisez
    <code class="literal">initdb --locale=fr_CA --lc-monetary=en_US</code>.
   </p><p>
    Si vous voulez un système qui se comporte comme s'il n'avait aucun
    support des locales, utilisez les locales spéciales <code class="literal">C</code>,
    ou l'équivalent <code class="literal">POSIX</code>.
   </p><p>
    Certaines catégories de locales doivent être fixées à la
    création de la base de données. Elles peuvent différer
    entre bases de données, mais, une fois la base
    créée, elles ne peuvent plus être modifiées.
    <code class="literal">LC_COLLATE</code> et <code class="literal">LC_CTYPE</code> sont
    ces catégories. Elles affectent l'ordre de tri des index, et doivent donc
    rester inchangées, les index sur les colonnes de texte risquant d'être
    corrompus dans le cas contraire.
    (Mais vous pouvez lever ces restrictions grâce aux collations, comme
    discuté dans <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a>.)
    Les valeurs par défaut de ces catégories
    sont déterminées à l'exécution d'<code class="command">initdb</code>,
    et utilisées à la création de nouvelles bases de données, sauf
    indication contraire dans la commande <code class="command">CREATE
    DATABASE</code>.
   </p><p>
    Les autres catégories de locale peuvent être modifiées à n'importe quel
    moment en configurant les variables d'environnement de même nom (voir
    <a class="xref" href="runtime-config-client.html#RUNTIME-CONFIG-CLIENT-FORMAT" title="19.11.3. Locale et formatage">Section 19.11.3</a> pour de plus amples
    détails). Les valeurs choisies par
    <code class="command">initdb</code> sont en fait juste écrites dans le fichier de
    configuration <code class="filename">postgresql.conf</code> pour servir de
    valeurs par défaut au démarrage du serveur. Si elles sont supprimées
    du fichier <code class="filename">postgresql.conf</code>, le serveur
    hérite des paramètres de son environnement d'exécution.
   </p><p>
    Notez que les locales du serveur sont déterminées par les
    variables d'environnement vues par le serveur, pas par celles de
    l'environnement d'un quelconque client. Il est donc important de
    configurer les bons paramètres de locales avant le démarrage du serveur.
    En conséquence, si les locales du client et du serveur
    diffèrent, les messages peuvent apparaître dans des langues différentes
    en fonction de leur provenance.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Hériter la locale de l'environnement d'exécution signifie, sur la
     plupart des systèmes d'exploitation, la chose suivante :
     pour une catégorie de locales donnée (disons la collation)
     les variables d'environnement suivantes sont consultées dans cet ordre
     jusqu'à en trouver une qui est définie :
     <code class="envar">LC_ALL</code>,
     <code class="envar">LC_COLLATE</code> (ou la variable correspondant à la catégorie)
     et <code class="envar">LANG</code>. Si aucune de ces variables n'est définie,
     la locale devient par défaut <code class="literal">C</code>.
    </p><p>
     Certaines bibliothèques de localisation regardent aussi la variable
     d'environnement <code class="envar">LANGUAGE</code>, laquelle surcharge tout autre
     paramètre pour fixer la langue des messages. En cas de doute,
     lire la documentation du système d'exploitation,
     en particulier la partie concernant <span class="application">gettext</span>.
    </p></div><p>
    Pour permettre la traduction des messages dans la langue préférée de
    l'utilisateur, <acronym class="acronym">NLS</acronym> doit avoir été activé à la
    compilation (<code class="literal">configure --enable-nls</code>). Le reste
    de l'outillage des locales est automatiquement inclus.
   </p></div>

### 23\.1\.2\. Comportement { id="LOCALE-BEHAVIOR" }

<div class="pgContent"><p>
    Le paramétrage de la locale influence les fonctionnalités SQL
    suivantes :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       l'ordre de tri dans les requêtes utilisant <code class="literal">ORDER BY</code>
       ou les opérateurs de comparaison standards sur des données de type
       texte ;
       <a id="id-1.6.10.3.5.2.1.1.1.2" class="indexterm"></a>
      </p></li><li class="listitem"><p>
       les fonctions <code class="function">upper</code>, <code class="function">lower</code> et <code class="function">initcap</code>
       <a id="id-1.6.10.3.5.2.1.2.1.4" class="indexterm"></a>
       <a id="id-1.6.10.3.5.2.1.2.1.5" class="indexterm"></a> ;
      </p></li><li class="listitem"><p>
       les opérateurs de correspondance de motifs (<code class="literal">LIKE</code>, <code class="literal">SIMILAR TO</code>
       et les expressions rationnelles de type POSIX) les locales affectent
       les opérateurs insensibles à la classe, et le classement des caractères par les expressions
       rationnelles portant sur des caractères ;
       <a id="id-1.6.10.3.5.2.1.3.1.3" class="indexterm"></a>
       <a id="id-1.6.10.3.5.2.1.3.1.4" class="indexterm"></a>
      </p></li><li class="listitem"><p>
       la famille des fonctions <code class="function">to_char</code>.
       <a id="id-1.6.10.3.5.2.1.4.1.2" class="indexterm"></a> ;
      </p></li><li class="listitem"><p>
       l'utilisation d'index avec des clauses <code class="literal">LIKE</code>.
      </p></li></ul></div><p>
   </p><p>
    L'inconvénient du support dans <span class="productname">PostgreSQL</span>
    des locales (autres que <code class="literal">C</code> ou <code class="literal">POSIX</code>)
    est l'impact sur les performances. Il ralentit la gestion
    des caractères, et empêche l'utilisation des index ordinaires lors d'un
    <code class="literal">LIKE</code>. Pour cette raison, il est préférable de
    n'utiliser les locales qu'en cas de réel besoin.
   </p><p>
    Toutefois, il existe plusieurs classes d'opérateurs personnalisées
    pour permettre à <span class="productname">PostgreSQL</span> d'utiliser
    des index avec les clauses <code class="literal">LIKE</code> et une locale
    autre que <code class="literal">C</code>. Ces classes permettent
    la création d'un index réalisant une stricte comparaison caractère par
    caractère, en ignorant les règles de comparaison des locales ; se référer à
    la <a class="xref" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Section 11.10</a> pour plus d'informations. Une autre
    possibilité est de créer des index en utilisant la collation
    <code class="literal">C</code>, comme discuté dans
    <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a>.
   </p></div>

### 23\.1\.3\. Sélectionner les locales { id="LOCALE-SELECTING-LOCALES" }

<div class="pgContent"><p>
    Les locales peuvent être sélectionnées dans différentes configurations
    suivant les besoins. L'aperçu ci-dessus montrait comment les locales sont
    spécifiées en utilisant <code class="command">initdb</code> pour configurer les
    valeurs par défaut pour l'instance complète. La liste suivante montre où les
    locales peuvent être sélectionnées. Chaque élément fournit les valeurs par
    défaut pour les éléments suivants, et chaque élément inférieur permet de
    surcharger les valeurs par défaut sur une granularité plus fine.
   </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
      Comme expliqué ci-dessus, l'environnement du système d'exploitation
      fournit les valeurs par défaut pour les locales d'une instance tout juste
      initialisée. Dans de nombreux cas, c'est suffisant : si le système
      d'exploitation est configuré pour le langage/territoire désiré, alors
      <span class="productname">PostgreSQL</span> se comportera par défaut suivant
      cette locale.
     </p></li><li class="listitem"><p>
      Comme affiché ci-dessus, les options en ligne de commande
      d'<code class="command">initdb</code> indiquent les paramétrages de la locale pour
      une instance tout juste initialisée. Utilisez-les si le système
      d'exploitation n'a pas la configuration de locale que vous souhaitez pour
      votre système de bases de données.
     </p></li><li class="listitem"><p>
      Une locale peut être sélectionnée séparément pour chaque base de données.
      La commande SQL <code class="command">CREATE DATABASE</code> et son équivalent en
      ligne de commande, <code class="command">createdb</code>, ont des options pour cela.
      Utilisez-la par exemple si une instance contient des bases avec plusieurs
      propriétaires ayant des besoins différents.
     </p></li><li class="listitem"><p>
      Les configurations de locale peuvent être faites pour les colonnes
      individuelles des tables. Il faut passer par un objet SQL appelé une
      <em class="firstterm">collation</em>, qui est expliqué dans
      <a class="xref" href="collation.html" title="23.2. Support des collations">Section 23.2</a>. Utilisez-la par exemple pour trier des
      données dans différentes langues ou pour personnaliser l'ordre de tri
      d'une table particulière.
     </p></li><li class="listitem"><p>
      Enfin, les locales peuvent être sélectionnées pour une requête
      individuelle. De nouveau, cela utilise des objets SQL de collation. Cela
      permet de modifier l'ordre de tri en se basant sur un choix au moment de
      l'exécution ou pour une expérimentation.
     </p></li></ol></div></div>

### 23\.1\.4\. Fournisseurs de locale { id="LOCALE-PROVIDERS" }

<div class="pgContent"><p>
    Un fournisseur de locale spécifie la bibliothèque qui définit le
    comportement de la locale pour les classifications de collation et de
    caractères.
   </p><p>
    Les commandes et outils qui sélectionnent les paramètres de la locale, comme
    décrit ci-dessus, ont tous une option pour sélectionner le fournisseur de la
    locale. Voici un exemple pour initialiser une instance de bases en utilisant
    le fournisseur ICU :
</p><pre class="programlisting">
initdb --locale-provider=icu --icu-locale=en
</pre><p>
    Voir la description des commandes et programmes respectifs pour les détails.
    Notez que vous pouvez mélanger les fournisseurs de locale sur différentes
    granularités, par exemple utiliser <code class="literal">libc</code> par défaut pour
    l'instance, mais avoir une base qui utilise le fournisseur
    <code class="literal">icu</code>, puis avoir les objets de collation utilisant un des
    fournisseurs dans ces bases.
   </p><p>
    Quelque soit le fournisseur de la locale, le système d'exploitation est
    toujours utilisé pour fournir un certain comportement dépendant de la
    locale, tels que les messages (voir <a class="xref" href="runtime-config-client.html#GUC-LC-MESSAGES">lc_messages</a>).
   </p><p>
    Les fournisseurs de locale disponibles sont listés ci-dessous :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">builtin</code></span></dt><dd><p>
       Le fournisseur <code class="literal">builtin</code> utilise des opérations
       internes. Seules les locales <code class="literal">C</code>,
       <code class="literal">C.UTF-8</code> et <code class="literal">PG_UNICODE_FAST</code> sont
       supportées par ce fournisseur.
      </p><p>
       Le comportement de la locale <code class="literal">C</code> est identique au
       comportement de la locale <code class="literal">C</code> du fournisseur libc.
       Lors de l'utilisation de cette locale, le comportement pourrait
       dépendre de l'encodage de la base.
      </p><p>
       La locale <code class="literal">C.UTF-8</code> est disponible uniquement quand
       l'encodage de la base est <code class="literal">UTF-8</code>, et le comportement
       est basé sur Unicode. La collation utilise uniquement les valeurs des
       codes points. Les classes de caractères pour les expressions
       rationnelles sont basés sur les sémantiques "POSIX Compatible",
       et la correspondance de casse est le variant simple.
      </p><p>
       La locale <code class="literal">PG_UNICODE_FAST</code> est uniquement disponible
       quand l'encodage de la base est <code class="literal">UTF-8</code>, et le
       comportement est basé sur Unicode. La collation utilise seulement les
       valeurs de point code. Les classes de caractères pour les expressions
       rationnelles sont basées sur les sémantiques "Standard", et la
       correspondance est la variante complète.
      </p></dd><dt><span class="term"><code class="literal">icu</code></span></dt><dd><p>
       Le fournisseur <code class="literal">icu</code> utilise la bibliothèque externe
       ICU<a id="id-1.6.10.3.7.6.2.2.1.2" class="indexterm"></a>.
       <span class="productname">PostgreSQL</span> doit avoir été compilé en
       conséquence.
      </p><p>
       ICU fournit le comportement de classification de la collation et des
       caractères du système d'exploitation et de l'encodage de base, qui est
       préférable si vous vous attendez à changer vers d'autres plateformes
       sans changement dans les résultats. <code class="literal">LC_COLLATE</code> et
       <code class="literal">LC_CTYPE</code> peuvent être configurés indépendamment de
       la locale ICU.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Pour le fournisseur ICU, les résultats peuvent dépendre de la version
        utilisée pour la bilbliothèque ICU car elle est mise à jour pour
        refléter les changements dans les langues.
       </p></div></dd><dt><span class="term"><code class="literal">libc</code></span></dt><dd><p>
       Le fournisseur <code class="literal">libc</code> utilise la bibliothèque C
       du système d'exploitation. Le comportement de classification de
       la collation et des caractères est contrôlé par les paramètres
       <code class="literal">LC_COLLATE</code> et
       <code class="literal">LC_CTYPE</code>, donc elles ne peuvent pas être
       configurées indépendamment.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Le même nom de locale pourrait avoir un comportement différent sur
        des plateformes différentes utilisant le fournisseur libc.
       </p></div></dd></dl></div></div>

### 23\.1\.5\. Locales ICU { id="ICU-LOCALES" }

#### 23\.1\.5\.1\. Noms des locales ICU { id="ICU-LOCALE-NAMES" }

<div class="pgContent"><p>
     Le format ICU pour les noms de locale est une <a class="link" href="locale.html#ICU-LANGUAGE-TAG" title="23.1.5.3. Etiquette de langage">étiquette de langage</a>.

</p></div>

```sql
CREATE COLLATION mycollation1 (provider = icu, locale = 'ja-JP');
CREATE COLLATION mycollation2 (provider = icu, locale = 'fr');
```

<div class="pgContent"><p>
    </p></div>

#### 23\.1\.5\.2\. Canonisation et validation de locale { id="ICU-CANONICALIZATION" }

<div class="pgContent"><p>
     Quand un nouvel objet collation ICU ou base de données avec un fournisseur ICU est défini,
     le nom donné de la locale est transformé (<span class="quote">« <span class="quote">canonisé</span> »</span>) en une étiquette de langage s'il
     n'est pas déjà sous cette forme. Par exemple,

</p><pre class="screen">
CREATE COLLATION mycollation3 (provider = icu, locale = 'en-US-u-kn-true');
NOTICE:  using standard form "en-US-u-kn" for locale "en-US-u-kn-true"
CREATE COLLATION mycollation4 (provider = icu, locale = 'de_DE.utf8');
NOTICE:  using standard form "de-DE" for locale "de_DE.utf8"
</pre><p>

     Si vous voyez cette notification, assurez vous que le <code class="symbol">fournisseur</code>
     et la <code class="symbol">locale</code> sont bien le résultat attendu. Pour des résultats
     cohérents lors de l'utilisation du fournisseur ICU, spécifiez l'<a class="link" href="locale.html#ICU-LANGUAGE-TAG" title="23.1.5.3. Etiquette de langage">étiquette de langage</a>
     canonique au lieu de s'appuyer sur la transformation.
    </p><p>
     Une locale sans nom de langage, ou le nom de langage spécial
     <code class="literal">root</code>, est transformée pour avoir le langage
     <code class="literal">und</code> ("indéfini").
    </p><p>
     ICU peut transformer la plupart des noms de locales libc, ainsi que
     d'autre formats, en étiquette de langage pour faciliter la transition vers ICU. Si
     un nom de locale libc est utilisé en ICU, il peut ne pas avoir exactement le
     même comportement qu'en libc.
    </p><p>
     S'il y a un problème d'interprétation de nom de locale, ou si le nom de locale
     représente un langage ou une région non reconnus par ICU, vous verrez l'avertissement
     suivant :

</p><pre class="screen">
CREATE COLLATION nonsense (provider = icu, locale = 'nonsense');
WARNING:  ICU locale "nonsense" has unknown language "nonsense"
HINT:  To disable ICU locale validation, set parameter icu_validation_level to DISABLED.
CREATE COLLATION
</pre><p>
     <a class="xref" href="runtime-config-client.html#GUC-ICU-VALIDATION-LEVEL">icu_validation_level</a> contrôle comment le message est
     affiché. À moins qu'il soit affiché à <code class="literal">ERROR</code>, la collation
     sera toujours créée,
     mais le comportement pourrait ne pas être ce qui est attendu par l'utilisateur.
    </p></div>

#### 23\.1\.5\.3\. Etiquette de langage { id="ICU-LANGUAGE-TAG" }

<div class="pgContent"><p>
     Une étiquette de langage, définie en BCP 47, est un identifiant standardisé utilisé
     pour identifier les langages, régions et autres informations à propos d'une locale.
    </p><p>
     Les étiquettes de langage basiques sont simplement
     <em class="replaceable"><code>langage</code></em><code class="literal">-</code><em class="replaceable"><code>région</code></em> ;
     ou même juste <em class="replaceable"><code>langage</code></em>. Le
     <em class="replaceable"><code>langage</code></em> est un code de langage
     (i.e. <code class="literal">fr</code> pour le français), et
     <em class="replaceable"><code>région</code></em> est un code de région
     (i.e. <code class="literal">CA</code> pour le Canada). Par exemple :
     <code class="literal">ja-JP</code>, <code class="literal">de</code> ou
     <code class="literal">fr-CA</code>.
    </p><p>
     Les paramètres de collation peuvent être inclus dans l'étiquette de langage
     pour personnaliser le comportement de la collation. ICU permet une personnalisation
     étendue, telle que la sensibilité (ou insensibilité) aux accents, casse, et ponctuation ;
     traitement des chiffres à l'intérieur du texte ; et bien d'autres options pour
     satisfaire une variété de cas d'usage.
    </p><p>
     Pour inclure ces informations de collation supplémentaires dans une étiquette
     de langage, ajouter <code class="literal">-u</code>,
     qui indique qu'il y a des paramètres supplémentaires de collation, suivi par une ou
     plusieurs paires
     <code class="literal">-</code><em class="replaceable"><code>clé</code></em><code class="literal">-</code><em class="replaceable"><code>valeur</code></em>
     La <em class="replaceable"><code>clé</code></em> est la clé pour le <a class="link" href="collation.html#ICU-COLLATION-SETTINGS" title="23.2.3.2. Paramètres de collation pour une locale ICU">paramètre de collation</a> et
     <em class="replaceable"><code>valeur</code></em> est la valeur valide pour ce paramètre. Pour les
     paramètres booléens, la <code class="literal">-</code><em class="replaceable"><code>clé</code></em>
     peut être spécifiée sans <code class="literal">-</code><em class="replaceable"><code>valeur</code></em>
     correspondante, ce qui implique une valeur à <code class="literal">true</code>.
    </p><p>
     Par exemple, l'étiquette de langage <code class="literal">en-US-u-kn-ks-level2</code>
     signifie une locale avec le langage Anglais dans la région US, avec des paramètres
     de collation <code class="literal">kn</code> affecté à <code class="literal">true</code> et
     <code class="literal">ks</code> affecté à <code class="literal">level2</code>. Ces paramètres
     signifient que la collation sera insensible à la casse et traitera une séquence
     de chiffres comme un nombre unique :

</p><pre class="screen">
CREATE COLLATION mycollation5 (provider = icu, deterministic = false, locale = 'en-US-u-kn-ks-level2');
SELECT 'aB' = 'Ab' COLLATE mycollation5 as result;
 result
--------
 t
(1 row)

SELECT 'N-45' &lt; 'N-123' COLLATE mycollation5 as result;
 result
--------
 t
(1 row)
</pre><p>
    </p><p>
     Voir <a class="xref" href="collation.html#ICU-CUSTOM-COLLATIONS" title="23.2.3. Collations personalisées ICU">Section 23.2.3</a> pour les détails
     et exemples supplémentaires d'utilisation des étiquettes de langage
     avec informations personalisées des collations pour la locale.
    </p></div>

### 23\.1\.6\. Problèmes { id="LOCALE-PROBLEMS" }

<div class="pgContent"><p>
    Si le support des locales ne fonctionne pas au regard des explications ci-dessus,
    vérifiez que le support au niveau du système d'exploitation est
    correctement configuré. Pour vérifier les locales installées sur
    le système, on peut utiliser la commande <code class="literal">locale -a</code>,
    si elle est fournie avec le système d'exploitation.
   </p><p>
    Il faut vérifier que <span class="productname">PostgreSQL</span> utilise
    effectivement la locale que vous pensez. Les paramètres <code class="envar">LC_COLLATE</code>
    et <code class="envar">LC_CTYPE</code> sont déterminés lors de la création de la base
    de données, et ne peuvent pas être modifiés, sauf en créant une nouvelle
    base de données.
    D'autres paramètres de locale, y compris <code class="envar">LC_MESSAGES</code> et
    <code class="envar">LC_MONETARY</code>, sont déterminés initialement par
    l'environnement dans lequel le serveur est lancé, mais peuvent être
    modifiés pendant l'exécution. Pour vérifier
    la locale active, utilisez la commande <code class="command">SHOW</code>.
   </p><p>
    Le répertoire <code class="filename">src/test/locale</code> de la distribution
    source contient une série de tests pour le support des locales dans
    <span class="productname">PostgreSQL</span>.
   </p><p>
    Certaines applications clientes, qui gèrent les erreurs en provenance du
    serveur en analysant le texte des messages associés, auront
    évidemment des problèmes lorsque ces messages du serveur seront
    dans une autre langue. Les auteurs de telles applications sont
    invités à utiliser plutôt le mécanisme de code d'erreur.
   </p><p>
    Le maintien de catalogues de traduction des messages nécessite les
    efforts permanents de beaucoup de volontaires souhaitant voir
    <span class="productname">PostgreSQL</span> parler correctement leur langue
    préférée. Si certains messages dans une langue ne sont pas disponibles, ou
    pas complètement traduits, toute aide est la bienvenue. Pour apporter
    votre aide à ce projet, consultez le <a class="xref" href="nls.html" title="Chapitre 56. Support natif des langues">Chapitre 56</a>, ou écrivez à
    la liste de diffusion des développeurs.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="charset.html" title="Chapitre 23. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 23. Localisation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="charset.html" title="Chapitre 23. Localisation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/locale.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="collation.html" title="23.2. Support des collations">23.2. Support des collations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/locale.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/charset.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
