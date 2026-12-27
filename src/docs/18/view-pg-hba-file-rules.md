---
title: "53.10. pg_hba_file_rules"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_hba_file_rules</code></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/view-pg-hba-file-rules.html">17</a> / <a href="../16/view-pg-hba-file-rules.html">16</a> / <a href="../15/view-pg-hba-file-rules.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-group.html" title="53.9. pg_group">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 53. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-ident-file-mappings.html" title="53.11. pg_ident_file_mappings">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.9. <code class="structname">pg_group</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.11. <code class="structname">pg_ident_file_mappings</code></td></tr></table></div></div>

## 53\.10\. <code class="structname">pg\_hba\_file\_rules</code> { id="VIEW-PG-HBA-FILE-RULES" }

<div class="pgContent"><a id="id-1.10.5.14.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_hba_file_rules</code> fournit un résumé du
   contenu du fichier de configuration d'authentification des clients, le
   fichier <code class="filename">pg_hba.conf</code>. Une ligne apparaît dans cette vue
   pour chaque ligne non vide et qui n'est pas un commentaire, avec des
   annotations indiquant si la règle a pu être appliquée avec succès.
  </p><p>
   Cette vue peut être utile pour vérifier si les modifications planifiées
   dans le fichier de configuration de l'authentification fonctionneront ou
   pour diagnostiquer un échec précédent. Notez que cette vue renvoie le
   contenu <span class="emphasis"><em>courant</em></span> du fichier et non pas ce qui a été
   chargé la dernière fois sur le serveur.
  </p><p>
   Par défaut, la vue <code class="structname">pg_hba_file_rules</code> peut
   seulement être lue par les superutilisateurs.
  </p><div class="table" id="id-1.10.5.14.6"><p class="title"><strong>Tableau 53.10. Colonnes de <code class="structname">pg_hba_file_rules</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_hba_file_rules" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">rule_number</code> <code class="type">int4</code>
      </p>
      <p>
       Numéro de cette règle, si valide, sinon <code class="literal">NULL</code>.
       Ceci indique l'ordre dans lequel chaque règle est considérée jusqu'à
       ce qu'une correspondance soit trouvée pendant l'authentification.
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">file_name</code> <code class="type">text</code>
      </p>
      <p>
       Nom du fichier contenant cette règle
      </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">line_number</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de ligne de cette règle dans <code class="filename">file_name</code>
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">type</code> <code class="type">text</code>
       </p>
       <p>
        Type de connexion
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">database</code> <code class="type">text[]</code>
       </p>
       <p>
        Liste des noms des bases de données pour lesquelles cette règle
        s'applique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">user_name</code> <code class="type">text[]</code>
       </p>
       <p>
        Liste des noms d'utilisateurs et de groupes pour lesquels cette
        règle s'applique
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">address</code> <code class="type">text</code>
       </p>
       <p>
        Nom d'hôte ou adresse IP, ou une valeur parmi <code class="literal">all</code>,
        <code class="literal">samehost</code>, et <code class="literal">samenet</code>. NULL pour
        les connexions locales.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">netmask</code> <code class="type">text</code>
       </p>
       <p>
        Masque d'adresse IP, ou NULL si non applicable
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">auth_method</code> <code class="type">text</code>
       </p>
       <p>
        Méthode d'authentification
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">options</code> <code class="type">text[]</code>
       </p>
       <p>
        Options spécifiées pour la méthode d'authentification
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">error</code> <code class="type">text</code>
       </p>
       <p>
        Si non NULL, un message d'erreur indiquant pourquoi cette ligne n'a pas
        pu être traitée
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Habituellement, une ligne reflétant une entrée incorrecte aura uniquement
   des valeurs pour les champs <code class="structfield">line_number</code> et
   <code class="structfield">error</code>.
  </p><p>
   Voir <a class="xref" href="client-authentication.html" title="Chapitre 20. Authentification du client">Chapitre 20</a> pour plus d'informations sur
   la configuration d'authentification des clients.
  </p></div>
