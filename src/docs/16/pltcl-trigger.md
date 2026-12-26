<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.6. Fonctions triggers en PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-dbaccess.html" title="44.5. Accès à la base de données depuis PL/Tcl" /><link rel="next" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Fonctions triggers en PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-dbaccess.html" title="44.5. Accès à la base de données depuis PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-event-trigger.html" title="44.7. Fonctions trigger sur événement en PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.5. Accès à la base de données depuis PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.7. Fonctions trigger sur événement en PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-TRIGGER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.6. Fonctions triggers en PL/Tcl <a href="#PLTCL-TRIGGER" class="id_link">#</a></h2></div></div></div><a id="id-1.8.9.10.2" class="indexterm"></a><p>
   Les fonctions trigger peuvent être écrites en PL/Tcl.
   <span class="productname">PostgreSQL</span> requiert qu'une fonction
   appelée en tant que trigger doit être déclarée comme une fonction
   sans arguments et retourner une valeur de type <code class="literal">trigger</code>.
  </p><p>
   L'information du gestionnaire du trigger est passée au corps de la
   fonction avec les variables suivantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="varname">$TG_name</code></span></dt><dd><p>
       Nom du trigger provenant de l'instruction <code class="command">CREATE
        TRIGGER</code>.
      </p></dd><dt><span class="term"><code class="varname">$TG_relid</code></span></dt><dd><p>
       L'identifiant objet de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_table_name</code></span></dt><dd><p>
       Le nom de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_table_schema</code></span></dt><dd><p>
       Le schéma de la table qui est à la cause du lancement
       du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_relatts</code></span></dt><dd><p>
       Une liste Tcl des noms des colonnes de la table, préfixée avec un
       élément de liste vide. Donc, rechercher un nom de colonne dans la liste
       avec la commande <code class="function">lsearch</code> de <span class="application">Tcl</span> renvoie le
       numéro de l'élément, en commençant à 1 pour la première colonne, de la
       même façon que les colonnes sont numérotées personnellement avec
       <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="varname">$TG_when</code></span></dt><dd><p>
       La chaîne <code class="literal">BEFORE</code>, <code class="literal">AFTER</code> ou
       <code class="literal">INSTEAD OF</code> suivant le type
       de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_level</code></span></dt><dd><p>
       La chaîne <code class="literal">ROW</code> ou <code class="literal">STATEMENT</code> suivant le type
       de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$TG_op</code></span></dt><dd><p>
       La chaîne <code class="literal">INSERT</code>, <code class="literal">UPDATE</code>,
       <code class="literal">DELETE</code> ou <code class="literal">TRUNCATE</code> suivant le
       type de l'événement du trigger.
      </p></dd><dt><span class="term"><code class="varname">$NEW</code></span></dt><dd><p>
       Un tableau associatif contenant les valeurs de la nouvelle ligne de la
       table pour les actions <code class="command">INSERT</code> ou <code class="command">UPDATE</code>
       ou vide pour <code class="command">DELETE</code>. Le tableau est indexé par nom de
       colonne. Les colonnes NULL n'apparaissent pas dans le tableau.
       Ce paramètre n'est pas initialisé pour les triggers de niveau instruction.
      </p></dd><dt><span class="term"><code class="varname">$OLD</code></span></dt><dd><p>
       Un tableau associatif contenant les valeurs de l'ancienne ligne de la
       table pour les actions <code class="command">UPDATE</code> or <code class="command">DELETE</code> ou vide
       pour <code class="command">INSERT</code>. Le tableau est indexé par nom de colonne. Les
       colonnes NULL n'apparaissent pas dans le tableau.
       Ce paramètre n'est pas initialisé pour les triggers de niveau instruction.
      </p></dd><dt><span class="term"><code class="varname">$args</code></span></dt><dd><p>
       Une liste Tcl des arguments de la fonction ainsi que
       l'instruction <code class="command">CREATE TRIGGER</code>. Ces arguments sont
       aussi accessibles par <code class="literal">$1</code> ...
       <code class="literal">$<em class="replaceable"><code>n</code></em></code> dans le corps de la
       fonction.
      </p></dd></dl></div><p>
  </p><p>
   Le code de retour d'une fonction trigger peut être faite avec une
   des chaînes <code class="literal">OK</code> ou <code class="literal">SKIP</code> ou une liste
   de paires nom de colonne/valeur renvoyée par la commande Tcl
   <code class="literal">array get</code>. Si la valeur de retour est
   <code class="literal">OK</code>, l'opération (<code class="command">INSERT</code>/<code class="command">UP
    DATE</code>/<code class="command">DELETE</code>) qui a lancé le trigger
   continuera normalement. <code class="literal">SKIP</code> indique au gestionnaire
   de triggers de supprimer silencieusement l'opération pour cette
   ligne. Si une liste est renvoyée, elle indique à PL/Tcl de renvoyer la
   ligne modifiée au gestionnaire de triggers ; le contenu de la
   ligne modifiée est spécifié par les noms de colonne et par les valeurs
   dans la liste. Toute colonne non mentionné dans la liste est configuré à
   NULL. Renvoyer une ligne modifiée n'a un intérêt que pour les triggers
   niveau ligne pour <code class="literal">BEFORE</code>, <code class="command">INSERT</code> ou
   <code class="command">UPDATE</code> pour laquelle la ligne modifiée sera insérée au
   lieu de celle donnée dans <code class="varname">$NEW</code> ; ou pour les
   triggers niveau ligne <code class="literal">INSTEAD OF</code>,
   <code class="command">INSERT</code> ou <code class="command">UPDATE</code> où la ligne
   renvoyée est utilisée comme données sources pour les clauses
   <code class="command">INSERT RETURNING</code> ou <code class="command">UPDATE
    RETURNING</code>. Dans les triggers <code class="literal">BEFORE</code>
   <code class="command">DELETE</code> ou <code class="literal">INSTEAD OF</code>
   <code class="command">DELETE</code> de niveau ligne, renvoyer une ligne modifiée a
   le même effet que renvoyer <code class="literal">OK</code>, autrement dit
   l'opération continue. La valeur de retour est ignorée pour les autres
   types de triggers.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    La liste de résultats peut être réalisée à partir une représentation en
    tableau de la ligne modifiée avec la commande Tcl <code class="literal">array
     get</code>.
   </p></div><p>
   Voici un petit exemple de fonction trigger qui force une valeur
   entière dans une table pour garder trace du nombre de mises à jour
   réalisées sur la ligne. Pour les nouvelles lignes insérées, la valeur est
   initialisée à 0 puis incrémentée à chaque opération de mise à jour.

   </p><pre class="programlisting">CREATE FUNCTION trigfunc_modcount() RETURNS trigger AS $$
    switch $TG_op {
        INSERT {
            set NEW($1) 0
        }
        UPDATE {
            set NEW($1) $OLD($1)
            incr NEW($1)
        }
        default {
            return OK
        }
    }
    return [array get NEW]
$$ LANGUAGE pltcl;

CREATE TABLE mytab (num integer, description text, modcnt integer);

CREATE TRIGGER trig_mytab_modcount BEFORE INSERT OR UPDATE ON mytab
    FOR EACH ROW EXECUTE FUNCTION trigfunc_modcount('modcnt');
   </pre><p>

   Notez que la fonction trigger elle-même ne connaît pas le nom de la
   colonne ; c'est fourni avec les arguments du trigger. Ceci permet
   à la fonction trigger d'être ré-utilisée avec différentes tables.
  </p></div></div></body></html>