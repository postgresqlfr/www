---
title: "8.3. Types caractère"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types caractère</span><div class="supported-versions">Supported Versions: <a href="../18/datatype-character.html">18</a> / <a href="../17/datatype-character.html">17</a> / <strong>16</strong> / <a href="../15/datatype-character.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-money.html" title="8.2. Types monétaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.2. Types monétaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-character.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-binary.html" title="8.4. Types de données binaires">8.4. Types de données binaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.3\. Types caractère { id="DATATYPE-CHARACTER" }

<div class="pgContent"><a id="id-1.5.7.11.2" class="indexterm"></a><a id="id-1.5.7.11.3" class="indexterm"></a><a id="id-1.5.7.11.4" class="indexterm"></a><a id="id-1.5.7.11.5" class="indexterm"></a><a id="id-1.5.7.11.6" class="indexterm"></a><a id="id-1.5.7.11.7" class="indexterm"></a><a id="id-1.5.7.11.8" class="indexterm"></a><a id="id-1.5.7.11.9" class="indexterm"></a><div class="table" id="DATATYPE-CHARACTER-TABLE"><p class="title"><strong>Tableau 8.4. Types caractère</strong></p><div class="table-contents"><table class="table" summary="Types caractère" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Nom</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">character varying(<em class="replaceable"><code>n</code></em>)</code>, <code class="type">varchar(<em class="replaceable"><code>n</code></em>)</code></td><td>Longueur variable avec limite</td></tr><tr><td><code class="type">character(<em class="replaceable"><code>n</code></em>)</code>, <code class="type">char(<em class="replaceable"><code>n</code></em>)</code>, <code class="type">bpchar(<em class="replaceable"><code>n</code></em>)</code></td><td>longueur fixe, complété par des espaces</td></tr><tr><td><code class="type">bpchar</code></td><td>longueur variable illimitée, complété par des espaces</td></tr><tr><td><code class="type">text</code></td><td>longueur variable illimitée</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Le <a class="xref" href="datatype-character.html#DATATYPE-CHARACTER-TABLE" title="Tableau 8.4. Types caractère">Tableau 8.4</a> présente les types
    génériques disponibles dans <span class="productname">PostgreSQL</span>.
   </p><p>
    <acronym class="acronym">SQL</acronym> définit deux types de caractères principaux :
    <code class="type">character varying(<em class="replaceable"><code>n</code></em>)</code> et
    <code class="type">character(<em class="replaceable"><code>n</code></em>)</code> où <em class="replaceable"><code>n</code></em>
    est un entier positif.
    Ces deux types permettent de stocker des chaînes de caractères de taille
    inférieure ou égale à <em class="replaceable"><code>n</code></em> (ce ne sont pas des octets).
    Toute tentative
    d'insertion d'une chaîne plus longue conduit à une erreur, à moins que les
    caractères en excès ne soient tous des espaces, auquel cas la chaîne
    est tronquée à la taille maximale (cette exception étrange est imposée
    par la norme <acronym class="acronym">SQL</acronym>).
    Néanmoins, si un utilisateur convertit explicitement une valeur en
    <code class="type">character varying(<em class="replaceable"><code>n</code></em>)</code> ou
    <code class="type">character(<em class="replaceable"><code>n</code></em>)</code>, alors toute valeur
    trop longue sera tronquée à <em class="replaceable"><code>n</code></em> caractères sans
    retourner d'erreur. (Ceci est aussi requis par le standard
    <acronym class="acronym">SQL</acronym>.)
    Si la chaîne à stocker est plus petite que la taille déclarée,
    les valeurs de type <code class="type">character</code> sont complétées par des
    espaces, celles de type <code class="type">character varying</code> sont stockées en
    l'état.
   </p><p>
    De plus, <span class="productname">PostgreSQL</span> fournit le type
    <code class="type">text</code> qui enregistre des chaînes de toute longueur. Bien que
    <code class="type">text</code> ne fasse pas partie du standard <acronym class="acronym">SQL</acronym>,
    plusieurs autres systèmes de gestion de bases de données SQL en disposent
    eux-aussi.
    <code class="type">text</code> est le type de données chaîne natif de
    <span class="productname">PostgreSQL</span> dans le sens où la plupart des
    fonctions internes opérant sur des chaînes sont déclarées comme prenant
    ou renvoyant du <code class="type">text</code>, et non pas du <code class="type">character
    varying</code>. Dans de nombreux cas, <code class="type">character varying</code>
    agit comme un <a class="link" href="domains.html" title="8.18. Types domaine">domaine</a> pour le
    type <code class="type">text</code>.
   </p><p>
    Le nom de type <code class="type">varchar</code> est un alias pour <code class="type">character
    varying</code>, alors que <code class="type">bpchar</code> (avec une indication de
    taille) et <code class="type">char</code> sont des alias pour <code class="type">character</code>.
    Les <code class="type">varchar</code> et <code class="type">char</code> sont définis dans le standard
    <acronym class="acronym">SQL</acronym> ; <code class="type">bpchar</code> est une extension de
    <span class="productname">PostgreSQL</span>.
   </p><p>
    Si indiqué, la longueur <em class="replaceable"><code>n</code></em> doit être supérieure à
    zéro et ne peut pas dépasser 10485760.  Si <code class="type">character varying</code>
    (ou <code class="type">varchar</code>) est utilisé sans indication de longueur, le type
    accepte les chaînes de toute taille.  Si <code class="type">bpchar</code> ne précise pas
    de longueur, il accepte aussi les chaînes de toute taille, mais les espaces
    en fin sont sémantiquement insignifiants.  Si <code class="type">character</code> (ou
    <code class="type">char</code>) n'indique pas de longueur, c'est équivalent à
    <code class="type">character(1)</code>.
   </p><p>
    Les valeurs de type <code class="type">character</code> sont complétées physiquement à
    l'aide d'espaces pour atteindre la longueur <em class="replaceable"><code>n</code></em>
    indiquée. Ces valeurs sont également stockées et affichées de cette façon.
    Cependant, les espaces de remplissage sont traités comme sémantiquement non
    significatifs et sont donc ignorés lors de la comparaison de deux valeurs
    de type <code class="type">character</code>.  Dans les collationnements où les espaces
    de remplissage sont significatifs, ce comportement peut produire des
    résultats inattendus, par exemple <code class="command">SELECT 'a '::CHAR(2) collate "C" &lt;
     E'a\n'::CHAR(2)</code> retourne vrai, même si la locale
    <code class="literal">C</code> considérerait qu'un espace est plus grand qu'un
    retour chariot. Les espaces de remplissage  sont supprimés lors de la
    conversion d'une valeur <code class="type">character</code> vers l'un des autres types
    chaîne.  Ces espaces <span class="emphasis"><em>ont</em></span> une signification sémantique
    pour les valeurs de type <code class="type">character varying</code> et
    <code class="type">text</code>, et lors de l'utilisation de la correspondance de
    motifs, par exemple avec <code class="literal">LIKE</code> ou avec les expressions
    rationnelles.
   </p><p>
    Les caractères pouvant être enregistrés dans chacun de ces types de
    données sont déterminés par le jeu de caractères de la base de données,
    qui a été sélectionné à la création de la base. Quelque soit le jeu de
    caractères spécifique, le caractère de code zéro (quelque fois appelé NUL)
    ne peut être enregistré. Pour plus d'informations, voir <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a>.
   </p><p>
    L'espace nécessaire pour une chaîne de caractères courte (jusqu'à 126 octets)
    est de un octet, plus la taille de la chaîne qui inclut le remplissage avec
    des espaces dans le cas du type <code class="type">character</code>. Les chaînes plus
    longues ont quatre octets d'en-tête au lieu d'un seul. Les chaînes longues
    sont automatiquement compressées par le système, donc le besoin pourrait
    être moindre. Les chaînes vraiment très longues sont stockées dans des
    tables supplémentaires, pour qu'elles n'empêchent pas d'accéder rapidement
    à des valeurs plus courtes.
    Dans tous les cas, la taille maximale possible pour une chaîne de
    caractères est de l'ordre de 1 Go. (La taille maximale pour
    <em class="replaceable"><code>n</code></em> dans la déclaration de type est inférieure.
    Il ne sert à rien de modifier ce comportement, car avec
    les encodages sur plusieurs octets, les nombres de caractères
    et d'octets peuvent être très différents. Pour stocker
    de longues chaînes sans limite supérieure précise, il est préférable
    d'utiliser les types
    <code class="type">text</code> et <code class="type">character varying</code> sans
    taille, plutôt que d'indiquer une limite de taille arbitraire.)
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Il n'y a aucune différence de performance parmi ces trois types, si ce
     n'est la place disque supplémentaire requise pour le type à remplissage
     et quelques cycles CPU supplémentaires pour vérifier la longueur lors du
     stockage dans une colonne contrainte par la taille. Bien que
     <code class="type">character(<em class="replaceable"><code>n</code></em>)</code> ait des avantages en
     termes de performance sur certains autres systèmes de bases de données, il
     ne dispose pas de ce type d'avantages dans
     <span class="productname">PostgreSQL</span> ; en fait,
     <code class="type">character(<em class="replaceable"><code>n</code></em>)</code> est habituellement le
     plus lent des trois à cause des coûts de stockage supplémentaires. Dans la
     plupart des situations, les types <code class="type">text</code> et <code class="type">character
      varying</code> peuvent être utilisés à leur place.
    </p></div><p>
    On peut se référer à la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a> pour obtenir plus d'informations
    sur la syntaxe des libellés de chaînes, et le <a class="xref" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Chapitre 9</a>
    pour des informations complémentaires sur les opérateurs et les fonctions.
   </p><div class="example" id="id-1.5.7.11.21"><p class="title"><strong>Exemple 8.1. Utilisation des types caractère</strong></p><div class="example-contents"><pre class="programlisting">CREATE TABLE test1 (a character(4));
INSERT INTO test1 VALUES ('ok');
SELECT a, char_length(a) FROM test1; -- <span id="co.datatype-char"></span>(1)
<code class="computeroutput">
  a   | char_length
------+-------------
 ok   |           2
</code>

CREATE TABLE test2 (b varchar(5));
INSERT INTO test2 VALUES ('ok');
INSERT INTO test2 VALUES ('bien      ');
INSERT INTO test2 VALUES ('trop long');
<code class="computeroutput">ERROR:  value too long for type character varying(5)</code>
INSERT INTO test2 VALUES ('trop long'::varchar(5)); -- troncature explicite
SELECT b, char_length(b) FROM test2;
<code class="computeroutput">
   b   | char_length
-------+-------------
 ok    |           2
 bien  |           5
 trop  |           5
</code></pre><div class="calloutlist"><table border="0" summary="Callout list"><tr><td width="5%" valign="top" align="left"><p><a href="#co.datatype-char">(1)</a> </p></td><td valign="top" align="left"><p>
       La fonction <code class="function">char_length</code> est décrite dans
       la <a class="xref" href="functions-string.html" title="9.4. Fonctions et opérateurs sur des chaînes de caractères">Section 9.4</a>.
      </p></td></tr></table></div></div></div><br class="example-break" /><p>
    Il y a deux autres types caractère de taille fixe dans
    <span class="productname">PostgreSQL</span>. Ils sont décrits dans le <a class="xref" href="datatype-character.html#DATATYPE-CHARACTER-SPECIAL-TABLE" title="Tableau 8.5. Types caractères spéciaux">Tableau 8.5</a>.
    Ils ne sont pas destinés à une utilisation générale, mais seulement
    par les catalogues systèmes internes.
    Le type <code class="type">name</code> est utilisé pour le stockage des identifiants.
    Sa taille est actuellement définie à 64 octets
    (63 utilisables plus le terminateur), mais doit être référencée en
    utilisant la constante <code class="symbol">NAMEDATALEN</code> en code source
    <code class="literal">C</code>. La taille est
    définie à la compilation (et est donc ajustable pour des besoins
    particuliers). La taille maximale par défaut peut éventuellement être
    modifiée dans une
    prochaine version. Le type <code class="type">"char"</code> (attention aux guillemets)
    est différent de <code class="type">char(1)</code> car il n'utilise qu'un seul octet
    de stockage et, de ce fait ne peut stocker qu'un seul caractère ASCII.
    Il est utilisé dans les catalogues système comme un type
    d'énumération simpliste.
   </p><div class="table" id="DATATYPE-CHARACTER-SPECIAL-TABLE"><p class="title"><strong>Tableau 8.5. Types caractères spéciaux</strong></p><div class="table-contents"><table class="table" summary="Types caractères spéciaux" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Taille de stockage</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">"char"</code></td><td>1 octet</td><td>type interne d'un octet</td></tr><tr><td><code class="type">name</code></td><td>64 octets</td><td>type interne pour les noms d'objets</td></tr></tbody></table></div></div><br class="table-break" /><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-money.html" title="8.2. Types monétaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.2. Types monétaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-character.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-binary.html" title="8.4. Types de données binaires">8.4. Types de données binaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datatype-character.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
