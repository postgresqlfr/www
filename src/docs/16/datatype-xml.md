---
title: "8.13. Type XML"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type <acronym class="acronym">XML</acronym></span><div class="supported-versions">Supported Versions: <a href="../18/datatype-xml.html">18</a> / <a href="../17/datatype-xml.html">17</a> / <strong>16</strong> / <a href="../15/datatype-xml.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="datatype-uuid.html" title="8.12. Type UUID"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.12. Type UUID</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-xml.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-json.html" title="8.14. Types JSON">8.14. Types JSON <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 8\.13\. Type <acronym class="acronym">XML</acronym> { id="DATATYPE-XML" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="datatype-xml.html#DATATYPE-XML-CREATING">8.13.1. Créer des valeurs XML</a></span></dt><dt><span class="sect2"><a href="datatype-xml.html#DATATYPE-XML-ENCODING-HANDLING">8.13.2. Gestion de l'encodage</a></span></dt><dt><span class="sect2"><a href="datatype-xml.html#DATATYPE-XML-ACCESSING-XML-VALUES">8.13.3. Accéder aux valeurs XML</a></span></dt></dl></div><a id="id-1.5.7.21.2" class="indexterm"></a><p>
      Le type de données <code class="type">xml</code> est utilisé pour stocker des données
      au format XML. Son avantage sur un champ de type <code class="type">text</code> est
      qu'il vérifie que les valeurs sont bien formées. De plus, il existe de
      nombreuses fonctions pour réaliser des opérations de vérification à partir
      de ce type ; voir la <a class="xref" href="functions-xml.html" title="9.15. Fonctions XML">Section 9.15</a>. L'utilisation
      de ce type de données requiert que l'étape de compilation ait utilisé
      l'option <code class="option">--with-libxml</code>.
     </p><p>
      Le type <code class="type">xml</code> peut stocker des <span class="quote">« <span class="quote">documents</span> »</span> bien
      formés, suivant la définition du standard XML, ainsi que des fragments
      de contenu (<span class="quote">« <span class="quote">content</span> »</span>), en référence au <a class="ulink" href="https://www.w3.org/TR/2010/REC-xpath-datamodel-20101214/#DocumentNode" target="_top"><span class="quote">« <span class="quote">nœud
        de document</span> »</span></a> plus permissif des modèle de données XQuery
      et XPath. Cela signifie que les fragments de contenu peuvent avoir plus
      d'un élément racine ou nœud caractère. L'expression
      <code class="literal"><em class="replaceable"><code>valeurxml</code></em> IS DOCUMENT</code>
      permet d'évaluer si une valeur <code class="type">xml</code> particulière
      est un document complet ou seulement un fragment de contenu.
     </p><p>
      Les limites et notes de compatibilité pour le type de données
      <code class="type">xml</code> sont disponibles dans <a class="xref" href="xml-limits-conformance.html" title="D.3. Limitations XML et conformité à SQL/XML">Section D.3</a>.
     </p></div>

### 8\.13\.1\. Créer des valeurs XML { id="DATATYPE-XML-CREATING" }

<div class="pgContent"><p>
       Pour produire une valeur de type <code class="type">xml</code> à partir d'une donnée de
       type caractère, utilisez la fonction <code class="function">xmlparse</code> :
       <a id="id-1.5.7.21.6.2.3" class="indexterm"></a>
       </p><pre class="synopsis">
XMLPARSE ( { DOCUMENT | CONTENT } <em class="replaceable"><code>valeur</code></em>)
       </pre><p>
       Quelques exemples :
       </p><pre class="programlisting">
XMLPARSE (DOCUMENT '&lt;?xml version="1.0"?&gt;&lt;book&gt;&lt;title&gt;Manual&lt;/title&gt;&lt;chapter&gt;...&lt;/chapter&gt;&lt;/book&gt;')
XMLPARSE (CONTENT 'abc&lt;foo&gt;bar&lt;/foo&gt;&lt;bar&gt;foo&lt;/bar&gt;')
</pre><p>
    Bien que cela soit la seule façon de convertir des chaînes de
    caractères en valeurs XML d'après le standard XML, voici des syntaxes
    spécifiques à PostgreSQL :
</p><pre class="programlisting">
xml '&lt;foo&gt;bar&lt;/foo&gt;'
'&lt;foo&gt;bar&lt;/foo&gt;'::xml
</pre><p>
   </p><p>
    Le type <code class="type">xml</code> ne valide pas les valeurs en entrée par rapport
    à une déclaration de type de document (DTD),
    <a id="id-1.5.7.21.6.3.2" class="indexterm"></a>
    même quand la valeur en entrée indique une DTD.
    Il n'existe pas encore de support pour la validation avec d'autres langages
    de schéma XML, comme XML Schema.
   </p><p>
    L'opération inverse, produisant une chaîne de caractères à partir d'une
    valeur au type <code class="type">xml</code>, utilise la fonction
    <code class="function">xmlserialize</code>:<a id="id-1.5.7.21.6.4.3" class="indexterm"></a>
</p><pre class="synopsis">
XMLSERIALIZE ( { DOCUMENT | CONTENT } <em class="replaceable"><code>value</code></em> AS <em class="replaceable"><code>type</code></em> [ [ NO ] INDENT ] )
</pre><p>
       <em class="replaceable"><code>type</code></em> peut être
       <code class="type">character</code>, <code class="type">character varying</code> ou
       <code class="type">text</code> (ou un alias de ces derniers). Encore une fois, d'après
       le standard SQL, c'est le seul moyen de convertir le type
       <code class="type">xml</code> vers les types caractère, mais PostgreSQL autorise aussi
       la conversion simple de la valeur.
      </p><p>
       L'option <code class="literal">INDENT</code> fait que le résultat sera joliment
       formaté alors que <code class="literal">NO INDENT</code> (qui est la valeur par
       défaut) émet simplement la chaîne de texte originale. Convertir
       vers un type caractère produit de la même façon la chaîne originale.
      </p><p>
       Lorsque les valeurs des chaînes de caractères sont converties vers ou à
       partir du type <code class="type">xml</code> sans passer par <code class="type">XMLPARSE</code> ou
       <code class="type">XMLSERIALIZE</code>, respectivement, le choix de
       <code class="literal">DOCUMENT</code> ou de <code class="literal">CONTENT</code> est
       déterminé par un paramètre de configuration niveau session,
       <span class="quote">« <span class="quote">XML OPTION</span> »</span>
       <a id="id-1.5.7.21.6.6.7" class="indexterm"></a>, qui peut être
       configuré par la commande habituelle :
       </p><pre class="synopsis">
SET XML OPTION { DOCUMENT | CONTENT };
       </pre><p>
       ou la syntaxe PostgreSQL :
       </p><pre class="synopsis">
SET xmloption TO { DOCUMENT | CONTENT };
       </pre><p>
       La valeur par défaut est <code class="literal">CONTENT</code>, donc toutes les formes
       de données XML sont autorisées.
      </p></div>

### 8\.13\.2\. Gestion de l'encodage { id="DATATYPE-XML-ENCODING-HANDLING" }

<div class="pgContent"><p>
       Une grande attention doit prévaloir lors de la gestion de plusieurs
       encodages sur le client, le serveur ou dans les données XML qui
       passent entre eux. Lors de l'utilisation du mode texte pour passer
       les requêtes au serveur et pour renvoyer les résultats au client
       (qui se trouve dans le mode normal), PostgreSQL convertit toutes les
       données de type caractère passées entre le client et le serveur et
       vice-versa suivant l'encodage spécifique de la destination finale ; voir la
       <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a>. Cela inclut les représentations textuelles
       des valeurs XML, comme dans les exemples ci-dessus, ce qui signifie
       que les déclarations d'encodage contenues dans les données XML pourraient
       devenir invalides lorsque les données sont converties vers un autre
       encodage lors du transfert entre le client et le serveur, alors que la
       déclaration de l'encodage n'est pas modifiée. Pour s'en sortir, une
       déclaration d'encodage contenue dans une chaîne de caractères
       présentée en entrée du type <code class="type">xml</code> est
       <span class="emphasis"><em>ignorée</em></span>, et le contenu est toujours supposé être de
       l'encodage du serveur. En conséquence, pour un traitement correct,
       ces chaînes de caractères de données XML doivent être envoyées du client
       dans le bon encodage. C'est de la responsabilité du client de soit
       convertir le document avec le bon encodage client avant de l'envoyer au
       serveur, soit d'ajuster l'encodage client de façon appropriée. En sortie,
       les valeurs du type <code class="type">xml</code> n'auront pas une déclaration
       d'encodage et les clients devront supposer que les données sont dans
       l'encodage du client.
      </p><p>
       Lors de l'utilisation du mode binaire pour le passage des paramètres
       de la requête au serveur et des résultats au client, aucune conversion
       de l'encodage n'est réalisée, donc la situation est différente.
       Dans ce cas, une déclaration d'encodage dans les données XML sera observée
       et, si elle est absente, les données seront supposées être en UTF-8 (comme
       requis par le standard XML ; notez que PostgreSQL ne supporte pas
       du tout UTF-16). En sortie, les données auront une déclaration d'encodage
       spécifiant l'encodage client, sauf si l'encodage client est UTF-8, auquel
       cas elle sera omise.
      </p><p>
       Le traitement des données XML avec PostgreSQL sera moins complexe et plus
       efficace si l'encodage des données, l'encodage client et l'encodage serveur sont
       identiques. Comme les données XML sont traitées en interne en UTF-8, les
       traitements seront plus efficaces si l'encodage serveur est aussi en
       UTF-8.
      </p><div class="caution"><h3 class="title">Attention</h3><p>
        Certaines fonctions relatives à XML pourraient ne pas fonctionner du tout
        sur des données non ASCII quand l'encodage du serveur n'est pas UTF-8. C'est
        un problème connu pour <code class="function">xmltable()</code> et
        <code class="function">xpath()</code> en particulier.
       </p></div></div>

### 8\.13\.3\. Accéder aux valeurs XML { id="DATATYPE-XML-ACCESSING-XML-VALUES" }

<div class="pgContent"><p>
       Le type de données <code class="type">xml</code> est inhabituel dans le sens où il ne
       dispose pas d'opérateurs de comparaison. Ceci est dû au fait qu'il n'existe
       pas d'algorithme de comparaison bien défini et utile pour des données XML.
       Une conséquence de ceci est que vous ne pouvez pas récupérer des lignes en
       comparant une colonne <code class="type">xml</code> avec une valeur de recherche. Les
       valeurs XML doivent du coup être typiquement accompagnées par un champ
       clé séparé comme un identifiant. Une autre solution pour la comparaison
       de valeurs XML est de les convertir en des chaînes de caractères, mais
       notez que la comparaison de chaînes n'a que peu à voir avec une
       méthode de comparaison XML utile.
      </p><p>
       Comme il n'y a pas d'opérateurs de comparaison pour le type de données
       <code class="type">xml</code>, il n'est pas possible de créer un index directement
       sur une colonne de ce type. Si une recherche rapide est souhaitée dans
       des données XML, il est toujours possible de convertir l'expression en
       une chaîne de caractères et d'indexer cette conversion. Il est aussi
       possible d'indexer une expression XPath. La vraie requête devra bien sûr
       être ajustée à une recherche sur l'expression indexée.
      </p><p>
       La fonctionnalité de recherche plein texte peut aussi être utilisée pour
       accélérer les recherches dans des données XML. Le support du prétraitement
       nécessaire n'est cependant pas disponible dans la distribution PostgreSQL.
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="datatype-uuid.html" title="8.12. Type UUID"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 8.12. Type UUID</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="datatype.html" title="Chapitre 8. Types de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/datatype-xml.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="datatype-json.html" title="8.14. Types JSON">8.14. Types JSON <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/datatype-xml.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/datatype.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
