---
title: "51.54. pg_subscription"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_subscription</code></span><div class="supported-versions">Supported Versions: <a href="../18/catalog-pg-subscription.html">18</a> / <strong>17</strong> / <a href="../16/catalog-pg-subscription.html">16</a> / <a href="../15/catalog-pg-subscription.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-statistic-ext-data.html" title="51.53. pg_statistic_ext_data">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 51. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-subscription-rel.html" title="51.55. pg_subscription_rel">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">51.53. <code class="structname">pg_statistic_ext_data</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 51.55. <code class="structname">pg_subscription_rel</code></td></tr></table></div></div>

## 51\.54\. <code class="structname">pg\_subscription</code> { id="CATALOG-PG-SUBSCRIPTION" }

<div class="pgContent"><a id="id-1.10.4.56.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_subscription</code> contient toutes les
   souscriptions existantes pour la réplication logique. Pour plus
   d'informations sur la réplication logique, voir <a class="xref" href="logical-replication.html" title="Chapitre 29. Réplication logique">Chapitre 29</a>.
  </p><p>
   Contrairement à la plupart des catalogues systèmes,
   <code class="structname">pg_subscription</code> est partagé parmi toutes les bases
   de données d'une instance. Il existe une seule copie de
   <code class="structname">pg_subscription</code> par instance, et non pas une par
   base de données.
  </p><p>
   L'accès à la colonne <code class="structfield">subconninfo</code> est interdite
   aux utilisateurs standards car elle pourrait contenir des mots de passe en
   clair.
  </p><div class="table" id="id-1.10.4.56.6"><p class="title"><strong>Tableau 51.54. Colonnes de <code class="structname">pg_subscription</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_subscription" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de la ligne (attribut caché ; doit être
        sélectionné explicitement)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subdbid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-database.html" title="51.15. pg_database"><code class="structname">pg_database</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la base de données où réside la souscription
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subskiplsn</code> <code class="type">pg_lsn</code>
      </p>
      <p>
       LSN de fin de la transaction dont les changements doivent être ignorés
       si le LSN est valide ; sinon <code class="literal">0/0</code>.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la souscription
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la souscription
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subenabled</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, la souscription est activée et doit répliquer
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subbinary</code> <code class="type">bool</code>
       </p>
       <p>
        Si true, la souscription demandera que le publieur envoie des données
        dans le format binaire
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">substream</code> <code class="type">char</code>
       </p>
       <p>
        Contrôle la gestion du flux des transactions en cours :
        <code class="literal">f</code> = interdit ce flux,
        <code class="literal">t</code> = divise les changements des transactions en cours
        sur disque et les applique une fois que la transaction est validée sur
        le publieur et reçue sur l'abonné,
        <code class="literal">p</code> = applique les modifications directement en utilisant
        un apply worker parallélisé si disponible
        (identique à <code class="literal">t</code> si aucun worker disponible)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subtwophasestate</code> <code class="type">char</code>
      </p>
      <p>
       Code d'état pour le mode de validation en deux phases :
       <code class="literal">d</code> = désactivé,
       <code class="literal">p</code> = activation en cours,
       <code class="literal">e</code> = activé
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subdisableonerr</code> <code class="type">bool</code>
      </p>
      <p>
       Si true, la souscription sera désactivée si un des workers détecte
       une erreur
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subpasswordrequired</code> <code class="type">bool</code>
      </p>
      <p>
       Si true, la souscription se verra obligée de fournir un mot de passe
       pour l'authentification
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subrunasowner</code> <code class="type">bool</code>
      </p>
      <p>
       Si true, la souscription sera exécutée avec les droits du propriétaire
       de la souscription
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">subfailover</code> <code class="type">bool</code>
      </p>
      <p>
       Si true, les slots de réplication associés (c'est-à-dire le slot
       principal et les slots de synchronisation de la table) de la base
       de données publieur sont activés pour être synchronisés vers les
       serveurs secondaires
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subconninfo</code> <code class="type">text</code>
       </p>
       <p>
        Chaîne de connexion vers la base de données source
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subslotname</code> <code class="type">name</code>
       </p>
       <p>
        Nom du slot de réplication dans la base de données source (aussi
        utilisé pour le nom origine de la réplication locale) ;
        null représente <code class="literal">NONE</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subsynccommit</code> <code class="type">text</code>
       </p>
       <p>
        Contient la valeur du paramètre <code class="varname">synchronous_commit</code>
        pour les processus workers de la souscription.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">subpublications</code> <code class="type">text[]</code>
       </p>
       <p>
        Tableau de noms de publications souscrites. Ceci référence les
        publications définies dans la base d'origine. Pour plus d'informations sur les
        publications, voir <a class="xref" href="logical-replication-publication.html" title="29.1. Publication">Section 29.1</a>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">suborigin</code> <code class="type">text</code>
      </p>
      <p>
       La valeur origine doit valoir soit <code class="literal">none</code> soit
       <code class="literal">any</code>. La valeur par défaut est <code class="literal">any</code>.
       Si <code class="literal">none</code>, la souscription demandera au publieur
       de n'envoyer que les changements qui n'ont pas une origine. Si
       <code class="literal">any</code>, le publieur envoie les changements quelque
       soit l'origine.
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>
