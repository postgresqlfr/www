<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE EXTENSION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER" /><link rel="next" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE EXTENSION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE EVENT TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE FOREIGN DATA WRAPPER</td></tr></table></div><div class="refentry" id="SQL-CREATEEXTENSION"><div class="titlepage"></div><a id="id-1.9.3.64.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE EXTENSION</span></h2><p>CREATE EXTENSION — installe une nouvelle extension</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE EXTENSION [ IF NOT EXISTS ] <em class="replaceable"><code>nom_extension</code></em>
    [ WITH ] [ SCHEMA <em class="replaceable"><code>nom_schema</code></em> ]
             [ VERSION <em class="replaceable"><code>version</code></em> ]
             [ CASCADE ]
  </pre></div><div class="refsect1" id="id-1.9.3.64.5"><h2>Description</h2><p>
   <code class="command">CREATE EXTENSION</code> charge une nouvelle extension dans la
   base de donnée courante. Il ne doit pas y avoir d'extension déjà chargée
   portant le même nom.
  </p><p>
   L'utilisateur qui exécute <code class="command">CREATE EXTENSION</code> devient le
   propriétaire de l'extension, ce qui est important pour les vérifications de
   droit ultérieurement, et devient aussi normalement le propriétaire de tout
   objet créé par le script de l'extension.
  </p><p>
   Charger une extension nécessite normalement les même droits que pour créer
   les objets qui le composent. Pour beaucoup d'extensions, cela signifie que
   l'attribut <code class="literal">SUPERUSER</code> est nécessaire. Néanmoins, si
   l'extension est marquée <em class="firstterm">de confiance</em> dans son
   fichier confiance, alors elle peut être installée par tout utilisateur
   disposant du droit <code class="literal">CREATE</code> sur la base de données
   actuelle. Dans ce cas, l'objet extension sera la propriété de l'utilisateur
   appelant, mais les objets contenus auront pour propriétaire le
   superutilisateur (sauf si le script de l'extension ne les affecte lui même
   à l'utilisateur appelant). Cette configuration donne à l'utilisateur
   appelant le droit de supprimer l'extension, mais pas de modifier les objets
   individuels qu'elle contient.
  </p><p>
   Le chargement d'une extension nécessite les mêmes droits que ceux
   qui permettent la création de ses objets. La plupart des extensions
   nécessitent ainsi des droits superutilisateur ou d'être le propriétaire
   de la base de donnée.
   L'utilisateur qui lance la commande <code class="command">CREATE EXTENSION</code>
   devient alors le propriétaire de l'extension (une vérification ultérieure
   des droits permettra de le confirmer) et le propriétaire de chacun
   des objets créé par le script de l'extension.
  </p></div><div class="refsect1" id="id-1.9.3.64.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si une extension de même nom existe déjà.
      Un simple message d'avertissement est alors rapporté. À noter que l'extension
      existante n'a potentiellement aucun lien avec l'extension qui aurait pu être créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Le nom de l'extension à installer. <span class="productname">PostgreSQL</span>
      créera alors l'extension en utilisant les instructions du fichier de contrôle
      <code class="literal">SHAREDIR/extension/</code><em class="replaceable"><code>nom_extension</code></em><code class="literal">.control</code> .
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schema</code></em></span></dt><dd><p>
      Le nom du schéma dans lequel installer les objets de l'extension, en supposant
      que l'extension permette de déplacer ses objets dans un autre schéma.
      Le schéma en question doit exister au préalable.
      Si ce nom n'est pas spécifié et que le fichier de contrôle de l'extension
      ne spécifie pas de schéma, le schéma par défaut en cours sera utilisé.
     </p><p>
      Si l'extension indique un paramètre <code class="literal">schema</code> dans son
      fichier contrôle, alors ce schéma ne peut pas être surchargé avec une
      clause <code class="literal">SCHEMA</code>. Habituellement, une erreur est levée
      si une clause <code class="literal">SCHEMA</code> est indiquée et qu'elle entre en
      conflit avec le paramètre <code class="literal">schema</code> de l'extension.
      Néanmoins, si la clause <code class="literal">CASCADE</code> est aussi indiquée,
      alors <em class="replaceable"><code>nom_schema</code></em> est ignoré
      s'il y a conflit. Le <em class="replaceable"><code>nom_schema</code></em> indiqué sera utilisé pour
      l'installation de toute extension qui ne précise pas
      <code class="literal">schema</code> dans son fichier contrôle.
     </p><p>
      Rappelez-vous que l'extension en soit n'est pas considérée comme étant
      dans un schéma. Les extensions ont des noms non qualifiés qui doivent
      être uniques au niveau de la base de données. Par contre, les objets
      appartenant à l'extension peuvent être dans des schémas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>version</code></em></span></dt><dd><p>
      La version de l'extension à installer. Il peut s'agir d'un identifiant
      autant que d'une chaîne de caractère. La version par défaut est celle
      spécifiée dans le fichier de contrôle de l'extension.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Installe automatiquement toute extension non déjà présente dont cette extension dépend.
      Leurs dépendances sont aussi automatiquement installées, récursivement. La clause
      <code class="literal">SCHEMA</code>, si elle est indiquée, s'applique à toutes les extensions
      installées de cette façon. Les autres options de l'instruction ne sont pas appliquées
      aux extensions créées automatiquement. En particulier, leurs versions par défaut
      sont toujours sélectionnées.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.64.7"><h2>Notes</h2><p>
   Avant d'utiliser la commande <code class="command">CREATE EXTENSION</code> pour charger
   une extension dans une base de données, il est nécessaire d'installer les fichiers qui l'accompagnent.
   Les informations de <a class="link" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Modules supplémentaires fournis</a>
   permettent d'installer les extensions fournies avec <span class="productname">PostgreSQL</span>.
  </p><p>
   Les extensions disponibles à l'installation sur le serveur peuvent être identifiées au moyen des vues systèmes
   <a class="link" href="view-pg-available-extensions.html" title="54.2. pg_available_extensions"><code class="structname">pg_available_extensions</code></a>
   et
   <a class="link" href="view-pg-available-extension-versions.html" title="54.3. pg_available_extension_versions"><code class="structname">pg_available_extension_versions</code></a>.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Installer une extension en tant que superutilisateur nécessite d'avoir
    confiance dans le fait que l'auteur de l'extension a écrit le script
    d'installation avec la sécurité en tpete. Il n'est pas particulièrement
    compliqué pour un utilisateur ayant de mauvaises intentions de créer des
    objets de type cheval de Troie qui comprométeront une exécution ultérieure
    d'un script d'extension mal écrit, permettant à l'utilisateur d'acquérir
    des droits superutilisateur. Néanmoins, les objets chevaux de Troie sont
    seulement dangereux s'ils se trouvent dans le
    <code class="varname">search_path</code> lors de l'exécution du script, signifiant
    qu'ils sont dans le schéma d'installation de l'extension ou dans le schéma
    d'une extension dont l'extension installée dépend. De ce fait, une bonne
    règle lors de la gestion d'extensions dont les scripts n'ont pas été
    validés est de les installer seulement dans des schémas pour lesquels le
    droit CREATE n'a pas été et ne sera jamais donné à des utilisateurs qui ne
    bénéficient pas d'une confiance complète. De même pour toute extension
    dont elle dépend.
   </p><p>
    Les extensions fournies avec <span class="productname">PostgreSQL</span> sont
    supposées être sécurisées contre les attaques à l'installation de ce type,
    sauf quelques unes dépendant d'autres extensions. Comme indiqué dans la
    documentation pour ces extensions, elles devraient être installées dans
    des schémas sécurisés ou installés dans les mêmes schémas que celles des
    extensions dont elles dépendant, ou les deux.
   </p></div><p>
   Pour obtenir des informations sur l'écriture de nouvelles extensions, consultez
   <a class="xref" href="extend-extensions.html" title="38.17. Empaqueter des objets dans une extension">Section 38.17</a>.
  </p></div><div class="refsect1" id="id-1.9.3.64.8"><h2>Exemples</h2><p>
   Installer l'extension <a class="link" href="hstore.html" title="F.18. hstore -- type de données clé/valeur hstore">hstore</a> dans la base de
   données courante, en plaçant ses objets dans le schéma
   <code class="literal">addons</code> :
   </p><pre class="programlisting">
CREATE EXTENSION hstore SCHEMA addons;
   </pre><p>
   Une autre façon d'accomplir la même chose :
   </p><pre class="programlisting">
SET search_path = addons;
CREATE EXTENSION hstore;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.64.9"><h2>Compatibilité</h2><p>
   La commande <code class="command">CREATE EXTENSION</code> est spécifique à
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.64.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="refentrytitle">ALTER EXTENSION</span></a>, <a class="xref" href="sql-dropextension.html" title="DROP EXTENSION"><span class="refentrytitle">DROP EXTENSION</span></a></span></div></div></div></body></html>