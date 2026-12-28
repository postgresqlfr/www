---
title: "F.49. uuid-ossp -- un générateur d'UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">uuid-ossp  --  un générateur d'UUID</span><div class="supported-versions">Supported Versions: <a href="../18/uuid-ossp.html">18</a> / <a href="../17/uuid-ossp.html">17</a> / <strong>16</strong> / <a href="../15/uuid-ossp.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="unaccent.html" title="F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/uuid-ossp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xml2.html" title="F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT">F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.49\. uuid\-ossp \-\- un générateur d'UUID { id="UUID-OSSP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-FUNCTIONS-SECT">F.49.1. Fonctions de <code class="literal">uuid-ossp</code></a></span></dt><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-BUILDING">F.49.2. Construire <code class="filename">uuid-ossp</code></a></span></dt><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-AUTHOR">F.49.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.60.2" class="indexterm"></a><p>
  Le module <code class="filename">uuid-ossp</code> fournit des fonctions qui
  permettent de créer des identifiants uniques universels (UUIDs) à l'aide
  d'algorithmes standard. Ce module fournit aussi des fonctions pour produire
  certaines constantes UUID spéciales. Ce module est uniquement nécessaire
  pour des fonctionnalités supplémentaires qui vont au delà de ce que fournit
  déjà le moteur <span class="productname">PostgreSQL</span>. Voir <a class="xref" href="functions-uuid.html" title="9.14. Fonctions UUID">Section 9.14</a> pour les méthodes internes de génération d'UUID.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p></div>

### F\.49\.1\. Fonctions de <code class="literal">uuid\-ossp</code> { id="UUID-OSSP-FUNCTIONS-SECT" }

<div class="pgContent"><p>
   <a class="xref" href="uuid-ossp.html#UUID-OSSP-FUNCTIONS" title="Tableau F.34. Fonctions pour la génération d'UUID">Tableau F.34</a> montre les fonctions disponibles pour
   générer des UUIDs.
   Les standards en question, ITU-T Rec. X.667, ISO/IEC 9834-8:2005, et
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc4122" target="_top">RFC 4122</a>,
   spécifient quatre algorithmes pour produire des UUID identifiés
   par les numéros de version 1, 3, 4 et 5. (Il n'existe pas d'algorithme
   version 2.)
   Chacun de ces algorithmes peut convenir pour un ensemble différent
   d'applications.
  </p><div class="table" id="UUID-OSSP-FUNCTIONS"><p class="title"><strong>Tableau F.34. Fonctions pour la génération d'UUID</strong></p><div class="table-contents"><table class="table" summary="Fonctions pour la génération d'UUID" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.60.5.3.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">uuid_generate_v1</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Cette fonction crée un UUID version 1. Ceci implique l'adresse MAC
        de l'ordinateur et un horodatage. Les UUID de ce type
        révèlent l'identité de l'ordinateur qui a créé l'identifiant et
        l'heure de création de cet identifiant, ce qui peut ne pas
        convenir pour certaines applications sensibles à la sécurité.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.60.5.3.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">uuid_generate_v1mc</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Cette fonction crée un UUID version 1, mais utilise une adresse
        MAC multicast à la place de la vraie adresse de l'ordinateur.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.60.5.3.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">uuid_generate_v3</code> ( <em class="parameter"><code>namespace</code></em> <code class="type">uuid</code>, <em class="parameter"><code>name</code></em> <code class="type">text</code> )
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Cette fonction crée un UUID version 3 dans l'espace de nom donné
        en utilisant le nom indiqué en entrée. L'espace de nom doit être
        une des constantes spéciales produites par les fonctions
        <code class="function">uuid_ns_*()</code> indiquées dans <a class="xref" href="uuid-ossp.html#UUID-OSSP-CONSTANTS" title="Tableau F.35. Fonctions renvoyant des constantes UUID">Tableau F.35</a>. (En théorie, cela peut être
        tout UUID.) Le nom est un identifiant dans l'espace de nom
        sélectionné.
       </p>

       <p>
        Par exemple :

        </p><pre class="programlisting">
         SELECT uuid_generate_v3(uuid_ns_url(), 'http://www.postgresql.org');
        </pre><p>

        Le paramètre name sera haché avec MD5, donc la version claire ne peut
        pas être récupérée à partir de l'UUID généré. La génération des UUID par
        cette méthode ne comprend aucun élément au hasard ou dépendant de
        l'environnement et est du coup reproductible.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_generate_v4</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Cette fonction crée un UUID version 4 qui est entièrement réalisé
        à partir de nombres aléatoires.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_generate_v5</code> ( <em class="parameter"><code>namespace</code></em> <code class="type">uuid</code>, <em class="parameter"><code>name</code></em> <code class="type">text</code> )
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Cette fonction crée un UUID version 5 qui fonctionne comme un UUID
        version 3 sauf que SHA-1 est utilisé comme méthode de hachage. La
        version 5 devrait être préférée à la version 3 car SHA-1 est
        considéré plus sécurisé que MD5.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="UUID-OSSP-CONSTANTS"><p class="title"><strong>Tableau F.35. Fonctions renvoyant des constantes UUID</strong></p><div class="table-contents"><table class="table" summary="Fonctions renvoyant des constantes UUID" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_nil</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Renvoie une constante UUID <span class="quote">« <span class="quote">nil</span> »</span>, qui ne correspond pas à
        un UUID réel.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_ns_dns</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Renvoie une constante désignant l'espace de nom pour les UUID.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_ns_url</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Renvoie une constante désignant l'espace de nom URL pour les UUID.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_ns_oid</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Renvoie une constante désignant l'espace de nom des identifiants
        d'objets ISO pour les UUIDs. (Ceci aboutit aux OID ASN.1, mais n'a
        pas de relation avec les OID de <span class="productname">PostgreSQL</span>.)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">uuid_ns_x500</code> ()
        → <code class="returnvalue">uuid</code>
       </p>
       <p>
        Renvoie une constante désignant l'espace de nom <span class="quote">« <span class="quote">X.500 distinguished
         name</span> »</span> (DN) pour les UUID.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.49\.2\. Construire <code class="filename">uuid\-ossp</code> { id="UUID-OSSP-BUILDING" }

<div class="pgContent"><p>
   Historiquement, ce module dépendant de la bibliothèque OSSP UUID, d'où
   provient le nom de ce module. Bien que la bibliothèque OSSP UUID soit
   toujours disponible sur <a class="ulink" href="http://www.ossp.org/pkg/lib/uuid/" target="_top">http://www.ossp.org/pkg/lib/uuid/</a>,
   elle n'est pas correctement maintenue, et devient de plus en plus difficile
   à porter vers de nouvelles plateformes. <code class="filename">uuid-ossp</code> peut
   maintenant être construit sans la bibliothèque OSSP sur certaines plateformes.
   Sur FreeBSD et certains dérivés BSD, les fonctions de création
   UUID sont incluses dans la bibliothèque <code class="filename">libc</code>. Sur Linux,
   macOS et quelques autres plateformes, les fonctions convenables sont
   fournies avec la bibliothèque <code class="filename">libuuid</code>, qui vient à
   l'origine du projet <code class="literal">e2fsprogs</code> (bien que sur les Linux
   modernes, il est considéré comme faisant partie de
   <code class="literal">util-linux-ng</code>). Lors de l'appel à
   <code class="filename">configure</code>, spécifiez <code class="option">--with-uuid=bsd</code>
   pour utiliser les fonctions BSD ou <code class="option">--with-uuid=e2fs</code> pour
   utiliser la <code class="filename">libuuid</code> de <code class="literal">e2fsprogs</code> ou
   encore <code class="option">--with-uuid=ossp</code> pour utiliser la bibliothèque OSSP
   UUID.
   Il se peut que plusieurs versions de cette bibliothèque soient disponibles
   sur une même machine, de ce fait, <code class="filename">configure</code> n'en choisit
   pas une de façon automatique.
  </p></div>

### F\.49\.3\. Auteur { id="UUID-OSSP-AUTHOR" }

<div class="pgContent"><p>
   Peter Eisentraut <code class="email">&lt;<a class="email" href="mailto:peter_e@gmx.net">peter_e@gmx.net</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="unaccent.html" title="F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/uuid-ossp.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xml2.html" title="F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT">F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/uuid-ossp.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/uuid-ossp.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
