<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.49. uuid-ossp -- un générateur d'UUID</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="unaccent.html" title="F.48. unaccent -- un dictionnaire de recherche plein texte qui supprime les accents" /><link rel="next" href="xml2.html" title="F.50. xml2 -- fonctionnalités de requêtage XPath et XSLT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">uuid-ossp  --  un générateur d'UUID</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="unaccent.html" title="F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime&#10;  les accents">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xml2.html" title="F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.48. unaccent  --  un dictionnaire de recherche plein texte qui supprime
  les accents </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.50. xml2  --  fonctionnalités de requêtage XPath et XSLT</td></tr></table></div><div class="sect1" id="UUID-OSSP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.49. uuid-ossp  --  un générateur d'UUID <a href="#UUID-OSSP" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-FUNCTIONS-SECT">F.49.1. Fonctions de <code class="literal">uuid-ossp</code></a></span></dt><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-BUILDING">F.49.2. Construire <code class="filename">uuid-ossp</code></a></span></dt><dt><span class="sect2"><a href="uuid-ossp.html#UUID-OSSP-AUTHOR">F.49.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.60.2" class="indexterm"></a><p>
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
 </p><div class="sect2" id="UUID-OSSP-FUNCTIONS-SECT"><div class="titlepage"><div><div><h3 class="title">F.49.1. Fonctions de <code class="literal">uuid-ossp</code> <a href="#UUID-OSSP-FUNCTIONS-SECT" class="id_link">#</a></h3></div></div></div><p>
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
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div><div class="sect2" id="UUID-OSSP-BUILDING"><div class="titlepage"><div><div><h3 class="title">F.49.2. Construire <code class="filename">uuid-ossp</code> <a href="#UUID-OSSP-BUILDING" class="id_link">#</a></h3></div></div></div><p>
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
  </p></div><div class="sect2" id="UUID-OSSP-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.49.3. Auteur <a href="#UUID-OSSP-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Peter Eisentraut <code class="email">&lt;<a class="email" href="mailto:peter_e@gmx.net">peter_e@gmx.net</a>&gt;</code>
  </p></div></div></div></body></html>