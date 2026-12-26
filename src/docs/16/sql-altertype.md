<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER TYPE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altertrigger.html" title="ALTER TRIGGER" /><link rel="next" href="sql-alteruser.html" title="ALTER USER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TYPE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertrigger.html" title="ALTER TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteruser.html" title="ALTER USER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER USER</td></tr></table></div><div class="refentry" id="SQL-ALTERTYPE"><div class="titlepage"></div><a id="id-1.9.3.42.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER TYPE</span></h2><p>
   ALTER TYPE
   — 
   Modifier la définition d'un type
  </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER TYPE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TYPE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TYPE <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER TYPE <em class="replaceable"><code>name</code></em> RENAME ATTRIBUTE <em class="replaceable"><code>attribute_name</code></em> TO <em class="replaceable"><code>new_attribute_name</code></em> [ CASCADE | RESTRICT ]
ALTER TYPE <em class="replaceable"><code>name</code></em> <em class="replaceable"><code>action</code></em> [, ... ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> ADD VALUE [ IF NOT EXISTS ] <em class="replaceable"><code>nouvelle_valeur_enumérée</code></em> [ { BEFORE | AFTER } <em class="replaceable"><code>valeur_enumérée</code></em> ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> ADD VALUE [ IF NOT EXISTS ] <em class="replaceable"><code>nouvelle_valeur_enum</code></em> [ { BEFORE | AFTER } <em class="replaceable"><code>valeur_enum_voisine</code></em> ]
ALTER TYPE <em class="replaceable"><code>nom</code></em> RENAME VALUE <em class="replaceable"><code>valeur_enum_existante</code></em> TO <em class="replaceable"><code>nouvelle_valeur_enum</code></em>
ALTER TYPE <em class="replaceable"><code>name</code></em> SET ( <em class="replaceable"><code>property</code></em> = <em class="replaceable"><code>value</code></em> [, ... ] )

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie de :</span>

    ADD ATTRIBUTE <em class="replaceable"><code>nom_attribut</code></em> <em class="replaceable"><code>type_de_donnée</code></em> [ COLLATE <em class="replaceable"><code>collationnement</code></em> ] [ CASCADE | RESTRICT ]
    DROP ATTRIBUTE [ IF EXISTS ] <em class="replaceable"><code>nom_attribut</code></em> [ CASCADE | RESTRICT ]
    ALTER ATTRIBUTE <em class="replaceable"><code>nom_attribut</code></em> [ SET DATA ] TYPE <em class="replaceable"><code>type_de_donnée</code></em> [ COLLATE <em class="replaceable"><code>collationnement</code></em> ] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.42.5"><h2>Description</h2><p>
   <code class="command">ALTER TYPE</code> modifie la définition d'un type existant. Les
   variantes suivantes existent :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">OWNER</code></span></dt><dd><p>
       Cette forme change le propriétaire du type.
      </p></dd><dt><span class="term"><code class="literal">RENAME</code></span></dt><dd><p>
       Cette forme change le nom du type.
      </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
       Cette forme déplace le type dans un autre schéma.
      </p></dd><dt><span class="term"><code class="literal">RENAME ATTRIBUTE</code></span></dt><dd><p>
       Cette forme n'est seulement utilisable que sur des types composites.
       Elle change le nom d'un attribut individuel du type.
      </p></dd><dt><span class="term"><code class="literal">ADD ATTRIBUTE</code></span></dt><dd><p>
       Cette forme ajoute un nouvel attribut à un type composite, en utilisant
       la même syntaxe que <a class="link" href="sql-createtype.html" title="CREATE TYPE"><code class="command">CREATE
       TYPE</code></a>.
      </p></dd><dt><span class="term"><code class="literal">DROP ATTRIBUTE [ IF EXISTS ]</code></span></dt><dd><p>
       Cette forme supprime un attribut d'un type composite. Si <code class="literal">IF
       EXISTS</code> est précisé et que l'attribut n'existe pas, aucune
       erreur n'est renvoyée. Dans ce cas, un avertissement est affichée à la
       place.
      </p></dd><dt><span class="term"><code class="literal">ALTER ATTRIBUTE ... SET DATA TYPE</code></span></dt><dd><p>
       Cette forme change le type d'un attribut d'un type composite.
      </p></dd><dt><span class="term"><code class="literal">ADD VALUE [ IF NOT EXISTS ] [ BEFORE | AFTER ]</code></span></dt><dd><p>
       Cette forme ajoute une valeur à une énumération. L'emplacement de la
       nouvelle valeur dans l'énumération peut être spécifié comme étant avant
       (<code class="literal">BEFORE</code>) ou après (<code class="literal">AFTER</code>) une des
       valeurs existantes. Dans le cas contraire, le nouvel élément est ajouté à
       la fin de la liste de valeurs.
      </p><p>
       Si <code class="literal">IF NOT EXISTS</code> est précisé, l'existence d'une valeur
       de même nom ne constitue par une erreur : un message d'avertissement
       sera envoyé mais aucune action ne sera prise. Dans le cas contraire, une
       erreur est renvoyée si la nouvelle valeur est déjà présente.
      </p></dd><dt><span class="term"><code class="literal">RENAME VALUE</code></span></dt><dd><p>
       Renomme une valeur d'un type énumération. La place de la valeur dans
       l'ordre de l'énumération n'est pas affecté. Une erreur sera renvoyée si
       la valeur spécifiée n'est pas présente ou si le nouveau nom est déjà
       présent.
      </p></dd><dt><span class="term">
      <code class="literal">SET ( <em class="replaceable"><code>propriété</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )</code>
     </span></dt><dd><p>
       Cette forme est applicable seulement sur les types de base. Elle permet
       l'ajustement d'un sous-ensemble des propriétés de type de base qui
       peuvent être définies dans  <code class="command">CREATE TYPE</code>. Ces
       propriétés peuvent être modifiées spécifiquement :

       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">RECEIVE</code> peut se voir affecter le nom d'une fonction
          d'entrée binaire ou <code class="literal">NONE</code> pour supprimer la fonction
          d'entrée binaire du type. L'utilisation de cette option requiert
          l'attribut <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">SEND</code> peut se voir affecter le nom d'une fonction de
          sortie binaire ou <code class="literal">NONE</code> pour supprimer la fonction
          de sortie binaire du type. L'utilisation de cette option requiert
          l'attribut <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">TYPMOD_IN</code> peut se voir affecter le nom d'une
          fonction de modificateur d'entrée du type ou <code class="literal">NONE</code>
          pour supprimer la fonction de modificateur d'entrée du type.
          L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">TYPMOD_OUT</code> peut se voir affecter le nom d'une
          fonction de modificateur de sortie du type ou <code class="literal">NONE</code>
          pour supprimer la fonction de modificateur de sortie du type.
          L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">ANALYZE</code> peut se voir affecter le nom d'une fonction
          de récupération des statistique pour ce type ou
          <code class="literal">NONE</code> pour supprimer la fonction de récupération des
          statistiques L'utilisation de cette option requiert l'attribut
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">SUBSCRIPT</code> peut être initialisé avec le nom d'une
          fonction de gestion d'indices spécifique au type, ou
          <code class="literal">NONE</code> pour supprimer la fonction de gestion
          d'indices du type. Utiliser cette fonction nécessite l'attribut de
          <code class="literal">SUPERUSER</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">STORAGE</code><a id="id-1.9.3.42.5.2.2.10.2.1.2.7.1.2" class="indexterm"></a>
          Peut être affecté à <code class="literal">plain</code>,
          <code class="literal">extended</code>, <code class="literal">external</code> ou
          <code class="literal">main</code> (voir <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a> pour
          plus d'informations sur ce que cela signifie). Cependant, passer de
          <code class="literal">plain</code> à un autre paramètre nécessite l'attribut
          <code class="literal">SUPERUSER</code> (car cela demande que toutes les
          fonctions de type C soient prêtes pour TOAST), et passer à
          <code class="literal">plain</code> depuis un autre paramétrage n'est pas
          autorisé du tout (car des valeurs de type TOAST peuvent déjà être
          contenues dans la base de données). Notez que modifier cette option ne
          modifie pas d'elle même les données stockées, elle permet juste de
          modifier la stratégie TOAST par défaut pour les colonnes de tables
          créées dans le futur. Voir <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a> pour
          changer la stratégie TOAST pour des colonnes d'une table existante.
         </p></li></ul></div><p>

       Voir <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a> pour plus de détail sur ces
       propriétés de type. Notez qu'une modification sur les propriétés de type
       de base sera propagée automatiquement sur les domaines basés sur ce type
       si cela s'avère nécessaire.
      </p></dd></dl></div><p>
  </p><p>
   Les actions <code class="literal">ADD ATTRIBUTE</code>, <code class="literal">DROP
   ATTRIBUTE</code>, et <code class="literal">ALTER ATTRIBUTE</code> peuvent être
   combinées dans une liste de modifications multiples à appliquer en parallèle.
   Il est ainsi possible d'ajouter et/ou modifier plusieurs attributs par une
   seule et même commande.
  </p><p>
   Seul le propriétaire du type peut utiliser <code class="command">ALTER TYPE</code>.
   Pour modifier le schéma d'un type, le droit <code class="literal">CREATE</code> sur le
   nouveau schéma est requis.  Pour modifier le propriétaire, vous devez être
   capable d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle
   propriétaire et ce rôle doit avoir
   le droit <code class="literal">CREATE</code> sur le schéma du type (ces restrictions
   assurent que la modification du propriétaire ne va pas au-delà de ce qui est
   possible par la suppression et la recréation du type ; toutefois, un
   superutilisateur peut modifier le propriétaire de n'importe quel type).
   Pour ajouter un attribut ou pour modifier le type d'un attribut, vous devez
   aussi avoir le droit <code class="literal">USAGE</code> sur le type de données de la
   colonne.
  </p></div><div class="refsect1" id="id-1.9.3.42.6"><h2>Paramètres</h2><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom du type à modifier (éventuellement qualifié du nom du schéma).
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
       Le nom du nouveau propriétaire du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma du type.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_attribut</code></em></span></dt><dd><p>
       Le nom de l'attribut à ajouter, modifier ou supprimer.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_attribute</code></em></span></dt><dd><p>
       Le nouveau nom de l'attribut à renommer.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_de_donnée</code></em></span></dt><dd><p>
       Le type de donnée pour l'attribut à ajouter ou modifier.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_valeur_enumérée</code></em></span></dt><dd><p>
       La nouvelle valeur à ajouter à la liste d'un type, ou le nouveau nom à
       donner à une valeur existante. Comme pour tous les littéraux, la
       valeur devra être délimitée par des guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeur_enumérée_voisine</code></em></span></dt><dd><p>
       La valeur existante d'une énumération par rapport à laquelle la nouvelle
       valeur doit être ajoutée (permet de déterminer l'ordre de tri du type
       énuméré). Comme pour tous les littéraux, la valeur existante devra être
       délimitée par des guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>valeur_enum_existante</code></em></span></dt><dd><p>
       La valeur existante de l'énumération qui doit être renommée.  Comme
       toutes les littéraux d'énumération, elle doit être délimitée par des
       guillemets simples.
      </p></dd><dt><span class="term"><em class="replaceable"><code>property</code></em></span></dt><dd><p>
       Le nom de la propriété du type à modifier ; voir ci-dessus pour les
       valeurs possibles.
      </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
       Propage automatiquement les opération sur les tables typées du type étant
       modifié, ainsi que leur descendants.
      </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
       Refuse les opérations si le type étant modifié est le type d'une table
       typée. C'est le comportement par défaut.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.42.7"><h2>Notes</h2><p>
   Si <code class="command">ALTER TYPE ... ADD VALUE</code> (la forme qui ajoute une
   nouvelle valeur à un type énuméré) est exécuté à l'intérieur d'un bloc
   transactionnel, la nouvelle valeur ne peut être utilisée qu'à partir d'après
   la validation de la transaction.
  </p><p>
   Les comparaisons faisant intervenir une valeur ajoutée à postériori peuvent
   quelquefois s'avérer plus lentes que celles portant uniquement sur les
   valeurs originales d'un type énuméré. Ce ralentissement ne devrait toutefois
   intervenir que si la position de la nouvelle valeur a été spécifiée en
   utilisant les options <code class="literal">BEFORE</code> ou <code class="literal">AFTER</code>,
   au lieu d'insérer la nouvelle valeur en fin de liste. Ce ralentissement peut
   également se produire, bien que la nouvelle valeur ait été insérée en fin
   d'énumération, en cas de <span class="quote">« <span class="quote">bouclage</span> »</span> du compteur des OID depuis
   la création du type énuméré. Le ralentissement est généralement peu
   significatif ; mais s'il s'avère important, il est toujours possible de
   retrouver les performances optimales par une suppression / recréation du type
   énuméré, ou encore par sauvegarde et rechargement de la base.
  </p></div><div class="refsect1" id="id-1.9.3.42.8"><h2>Exemples</h2><p>
   Pour renommer un type de données :
   </p><pre class="programlisting">
ALTER TYPE courrier_electronique RENAME TO courriel;
   </pre><p>
  </p><p>
   Donner la propriété du type <code class="literal">courriel</code> à
   <code class="literal">joe</code> :
   </p><pre class="programlisting">ALTER TYPE courriel OWNER TO joe;</pre><p>
  </p><p>
   Changer le schéma du type <code class="literal">courriel</code> en
   <code class="literal">clients</code> :
   </p><pre class="programlisting">ALTER TYPE courriel SET SCHEMA clients;</pre><p>
  </p><p>
   Ajouter un nouvel attribut à un type composite :
</p><pre class="programlisting">
ALTER TYPE compfoo ADD ATTRIBUTE f3 int;
   </pre><p>
  </p><p>
   Ajouter une nouvelle valeur à une énumération, en spécifiant sa position de
   tri :
   </p><pre class="programlisting">
ALTER TYPE colors ADD VALUE 'orange' AFTER 'red';
   </pre><p>
  </p><p>
   Pour renommer une valeur d'une énumération :
   </p><pre class="programlisting">
ALTER TYPE colors RENAME VALUE 'purple' TO 'mauve';
   </pre><p>
  </p><p>
   Créer une fonction I/O binaire pour un type existant :
   </p><pre class="programlisting">
CREATE FUNCTION mytypesend(mytype) RETURNS bytea ...;
CREATE FUNCTION mytyperecv(internal, oid, integer) RETURNS mytype ...;
ALTER TYPE mytype SET (
    SEND = mytypesend,
    RECEIVE = mytyperecv
);
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.42.9"><h2>Compatibilité</h2><p>
   Les variantes permettant d'ajouter et supprimer un attribut font partie du
   standard <acronym class="acronym">SQL</acronym> ; les autres variantes sont des
   extensions spécifiques à <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="SQL-ALTERTYPE-SEE-ALSO"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>, <a class="xref" href="sql-droptype.html" title="DROP TYPE"><span class="refentrytitle">DROP TYPE</span></a></span></div></div></div></body></html>