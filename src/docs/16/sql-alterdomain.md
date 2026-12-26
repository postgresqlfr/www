<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER DOMAIN</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES" /><link rel="next" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER DOMAIN</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER DEFAULT PRIVILEGES </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER EVENT TRIGGER</td></tr></table></div><div class="refentry" id="SQL-ALTERDOMAIN"><div class="titlepage"></div><a id="id-1.9.3.9.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER DOMAIN</span></h2><p>
   ALTER DOMAIN
   — 
   Modifier la définition d'un domaine
  </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    { SET DEFAULT <em class="replaceable"><code>expression</code></em> | DROP DEFAULT }
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    { SET | DROP } NOT NULL
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    ADD <em class="replaceable"><code>contrainte_de_domaine</code></em> [ NOT VALID ]
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    DROP CONSTRAINT [ IF EXISTS ] <em class="replaceable"><code>nom_de_contrainte</code></em> [ RESTRICT | CASCADE ]
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
     RENAME CONSTRAINT <em class="replaceable"><code>nom_de_contrainte</code></em> TO <em class="replaceable"><code>nouveau_nom_de_contrainte</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    VALIDATE CONSTRAINT <em class="replaceable"><code>nom_de_contrainte</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER DOMAIN <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

<span class="phrase">où <em class="replaceable"><code>contrainte_domaine</code></em>
vaut :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL | CHECK (<em class="replaceable"><code>expression</code></em>) }
  </pre></div><div class="refsect1" id="id-1.9.3.9.5"><h2>Description</h2><p>
   <code class="command">ALTER DOMAIN</code> modifie la définition d'un domaine.  Il
   existe plusieurs sous-formes :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span></dt><dd><p>
      Ces formes positionnent ou suppriment la valeur par défaut d'un domaine.
      Les valeurs par défaut ne s'appliquent qu'aux commandes
      <code class="command">INSERT</code> ultérieures ; les colonnes d'une table qui
      utilisent déjà le domaine ne sont pas affectées.
     </p></dd><dt><span class="term"><code class="literal">SET</code>/<code class="literal">DROP NOT NULL</code></span></dt><dd><p>
      Ces formes agissent sur l'acceptation ou le rejet des valeurs NULL par un
      domaine.  <code class="literal">SET NOT NULL</code> ne peut être utilisé que si les
      colonnes qui utilisent le domaine contiennent des valeurs non nulles.
     </p></dd><dt><span class="term"><code class="literal">ADD <em class="replaceable"><code>contrainte_domaine</code></em> [ NOT VALID ]</code></span></dt><dd><p>
      Cette forme ajoute une nouvelle contrainte à un domaine.
      Lorsqu'une nouvelle contrainte est ajoutée à un
      domaine, toutes les colonnes utilisant ce domaine seront vérifiées avec
      cette nouvelle contrainte. Cette vérification initiale peut être annulée
      en ajoutant l'option <code class="literal">NOT VALID</code> lors de l'ajout de la
      nouvelle contrainte ; la contrainte pourra à nouveau être activée en
      utilisant la commande <code class="command">ALTER DOMAIN ... VALIDATE
      CONSTRAINT</code>.  Les lignes nouvellement ajoutées ou modifiées sont
      toujours vérifiées pour l'ensemble des contraintes, y compris celles
      marquées <code class="literal">NOT VALID</code>. À noter enfin que l'option
      <code class="literal">NOT VALID</code> n'est acceptée que pour les contraintes de
      type <code class="literal">CHECK</code>.
     </p></dd><dt><span class="term"><code class="literal">DROP CONSTRAINT [ IF EXISTS ]</code></span></dt><dd><p>
      Cette forme supprime les contraintes sur un domaine. Si l'option
      <code class="literal">IF EXISTS</code> est spécifiée et que la contrainte n'existe
      pas, aucune erreur n'est retournée. Dans ce cas, un simple message
      d'avertissement est retourné.
     </p></dd><dt><span class="term"><code class="literal">RENAME CONSTRAINT</code></span></dt><dd><p>
      Cette forme modifie le nom de la contrainte d'un domaine.
     </p></dd><dt><span class="term"><code class="literal">VALIDATE CONSTRAINT</code></span></dt><dd><p>
      Cette forme valide une contrainte ajoutée précédemment avec l'option
      <code class="literal">NOT VALID</code>, c'est-à-dire qu'elle vérifie que les valeurs
      de chaque colonne utilisant ce type domaine satisfont la contrainte
      spécifiée.
     </p></dd><dt><span class="term"><code class="literal">OWNER</code></span></dt><dd><p>
      Cette forme change le propriétaire du domaine.
     </p></dd><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
      Cette forme modifie le nom du domaine.
     </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
      Cette forme change le schéma du domaine. Toute contrainte associée au
      domaine est déplacée dans le nouveau schéma.
     </p></dd></dl></div><p>
   Seul le propriétaire du domaine peut utiliser <code class="command">ALTER
   DOMAIN</code>. Pour modifier le schéma d'un domaine, le droit
   <code class="literal">CREATE</code> sur le nouveau schéma est également requis.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma du domaine.
   Ces restrictions assurent
   que la modification du propriétaire n'agissent pas au-delà de ce qui est
   réalisable en supprimant et en re-créant le domaine. Toutefois, un
   superutilisateur peut modifier le propriétaire de n'importe quel domaine.
  </p></div><div class="refsect1" id="id-1.9.3.9.6"><h2>Paramètres</h2><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom du domaine à modifier.
      </p></dd><dt><span class="term"><em class="replaceable"><code>contrainte_de_domaine</code></em></span></dt><dd><p>
       Nouvelle contrainte de domaine pour le domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_de_contrainte</code></em></span></dt><dd><p>
       Le nom d'une contrainte à supprimer ou renommer.
      </p></dd><dt><span class="term"><code class="literal">NOT VALID</code></span></dt><dd><p>
       Ne vérifie pas la validité de la contrainte appliquée aux valeurs des
       colonnes existantes.
      </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
       Les objets qui dépendent de la contrainte sont automatiquement supprimés,
       ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
      </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
       La contrainte n'est pas supprimée si des objets en dépendent. C'est le
       comportement par défaut.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom du domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_de_contrainte</code></em></span></dt><dd><p>
       Le nouveau nom de la contrainte.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
       Le nom de l'utilisateur nouveau propriétaire du domaine.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
       Le nouveau schéma du domaine.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.9.7"><h2>Notes</h2><p>
   Bien que <code class="command">ALTER DOMAIN ADD CONSTRAINT</code> essaie de vérifier
   que les données existantes satisfont la nouvelle contrainte, le test n'est
   pas absolu, parce que la commande ne peut pas <span class="quote">« <span class="quote">voir</span> »</span> les lignes
   de la table qui sont nouvellement insérées ou mises à jour et dont la
   transaction n'est pas encore validée. S'il y a un risque que des opérations
   concurrentes puissent insérer des données ne satisfaisant pas la contrainte,
   la manière de procéder consiste à ajouter la contrainte avec l'option
   <code class="literal">NOT VALID</code>, valider (commit) cette commande, attendre
   jusqu'à ce que toutes les transactions démarrées avant cette validation aient
   terminé, et alors exécuter <code class="command">ALTER DOMAIN VALIDATE
   CONSTRAINT</code> pour chercher les données qui violeraient la contrainte.
   Cette méthode est fiable parce qu'une fois que la création de contrainte a
   fait l'objet d'un commit, il est garanti que les nouvelles transactions sont
   soumises à cette contrainte pour toute nouvelle valeur du type domaine.
  </p><p>
   Actuellement, <code class="command">ALTER DOMAIN ADD CONSTRAINT</code>, <code class="command">ALTER
   DOMAIN VALIDATE CONSTRAINT</code> et <code class="command">ALTER DOMAIN SET NOT
   NULL</code> échoueront si le domaine nommé ou tout domaine dérivé est
   utilisé pour une colonne de type conteneur (type composé, tableau ou
   intervalle) dans toute table de la base de données. Il se pourrait que cela
   soit amélioré pour vérifier la nouvelle contrainte sur ce type de colonnes
   intégrées.
  </p></div><div class="refsect1" id="id-1.9.3.9.8"><h2>Exemples</h2><p>
   Ajouter une contrainte <code class="literal">NOT NULL</code> à un domaine :
   </p><pre class="programlisting">ALTER DOMAIN codezip SET NOT NULL;</pre><p>
   Supprimer une contrainte <code class="literal">NOT NULL</code> d'un domaine :
   </p><pre class="programlisting">ALTER DOMAIN codezip DROP NOT NULL;</pre><p>
  </p><p>
   Ajouter une contrainte de vérification à un domaine :
   </p><pre class="programlisting">ALTER DOMAIN codezip ADD CONSTRAINT verif_zip CHECK (char_length(VALUE) = 5);</pre><p>
  </p><p>
   Supprimer une contrainte de vérification d'un domaine :
   </p><pre class="programlisting">ALTER DOMAIN codezip DROP CONSTRAINT verif_zip;</pre><p>
  </p><p>
   Pour renommer une contrainte de vérification d'un domaine :
</p><pre class="programlisting">
ALTER DOMAIN codezip RENAME CONSTRAINT verif_zip TO zip_verif;
   </pre><p>
  </p><p>
   Déplacer le domaine dans un schéma différent :
   </p><pre class="programlisting">ALTER DOMAIN zipcode SET SCHEMA customers;</pre><p>
  </p></div><div class="refsect1" id="SQL-ALTERDOMAIN-COMPATIBILITY"><h2>Compatibilité</h2><p>
   <code class="command">ALTER DOMAIN</code> se conforme au standard
   <acronym class="acronym">SQL</acronym>, à l'exception des variantes <code class="literal">OWNER</code>,
   <code class="literal">RENAME</code>, <code class="literal">SET SCHEMA</code> et <code class="literal">VALIDATE
   CONSTRAINT</code>, qui sont des extensions
   <span class="productname">PostgreSQL</span>. L'option <code class="literal">NOT VALID</code>
   de la variante <code class="literal">ADD CONSTRAINT</code> est elle-aussi une extension
   de <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="SQL-ALTERDOMAIN-SEE-ALSO"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="refentrytitle">CREATE DOMAIN</span></a>, <a class="xref" href="sql-dropdomain.html" title="DROP DOMAIN"><span class="refentrytitle">DROP DOMAIN</span></a></span></div></div></div></body></html>