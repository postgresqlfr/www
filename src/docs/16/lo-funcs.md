<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>35.4. Fonctions du côté serveur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="lo-interfaces.html" title="35.3. Interfaces client" /><link rel="next" href="lo-examplesect.html" title="35.5. Programme d'exemple" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="largeobjects.html">Large Objects</a></span> » <span class="breadcrumb-node">Fonctions du côté serveur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="lo-interfaces.html" title="35.3. Interfaces client">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="largeobjects.html" title="Chapitre 35. Large Objects">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="lo-examplesect.html" title="35.5. Programme d'exemple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">35.3. Interfaces client </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.5. Programme d'exemple</td></tr></table></div><div class="sect1" id="LO-FUNCS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">35.4. Fonctions du côté serveur <a href="#LO-FUNCS" class="id_link">#</a></h2></div></div></div><p>
   Les fonctions côté serveur conçues pour la manipulation des « Large
   Objects » en SQL sont listées dans <a class="xref" href="lo-funcs.html#LO-FUNCS-TABLE" title="Tableau 35.1. Fonctions SQL orientées « Large Object »">Tableau 35.1</a>.
  </p><div class="table" id="LO-FUNCS-TABLE"><p class="title"><strong>Tableau 35.1. Fonctions SQL orientées « Large Object »</strong></p><div class="table-contents"><table class="table" summary="Fonctions SQL orientées « Large Object »" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">lo_from_bytea</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code>, <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
        → <code class="returnvalue">oid</code>
       </p>
       <p>
        Crée un « Large Object » et stocke des
        <em class="parameter"><code>data</code></em> dedans. Si le paramètre
        <em class="parameter"><code>loid</code></em> est zéro, alors le système va choisir un
        OID libre, sinon cet OID est utilisé (avec une erreur s'il existe
        déjà un « Large Object » sur cet OID). En cas de succès,
        l'OID du « Large Object » est renvoyé.
       </p>
       <p>
        <code class="literal">lo_from_bytea(0, '\xffffff00')</code>
        → <code class="returnvalue">24528</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">lo_put</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code>, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>data</code></em> <code class="type">bytea</code> )
        → <code class="returnvalue">void</code>
       </p>
       <p>
        Écrit <em class="parameter"><code>data</code></em> en commençant au décalage donné à
        l'intérieur du « Large Object », ce dernier étant agrandi
        si nécessaire.
       </p>
       <p>
        <code class="literal">lo_put(24528, 1, '\xaa')</code>
        → <code class="returnvalue"></code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.7.4.9.3.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">lo_get</code> ( <em class="parameter"><code>loid</code></em> <code class="type">oid</code> [<span class="optional">, <em class="parameter"><code>offset</code></em> <code class="type">bigint</code>, <em class="parameter"><code>length</code></em> <code class="type">integer</code> </span>] )
        → <code class="returnvalue">bytea</code>
       </p>
       <p>
        Extrait le contenu du « Large Object », ou une sous-chaîne
        de celui-ci.
       </p>
       <p>
        <code class="literal">lo_get(24528, 0, 3)</code>
        → <code class="returnvalue">\xffaaff</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Il existe d'autres fonctions côté serveur correspondant à chacune des
   fonctions côté client décrites précédemment. En fait, la plupart des
   fonctions côté client sont simplement des interfaces vers l'équivalent
   côté serveur. Celles qu'il est possible d'appeler via des commandes SQL
   sont
   <code class="function">lo_creat</code><a id="id-1.7.4.9.4.2" class="indexterm"></a>,
   <code class="function">lo_create</code>,
   <code class="function">lo_create</code><a id="id-1.7.4.9.4.5" class="indexterm"></a>,
   <code class="function">lo_unlink</code><a id="id-1.7.4.9.4.7" class="indexterm"></a>,
   <code class="function">lo_import</code><a id="id-1.7.4.9.4.9" class="indexterm"></a>
   et
   <code class="function">lo_export</code><a id="id-1.7.4.9.4.11" class="indexterm"></a>.
   Voici des exemples de leur utilisation :
   </p><pre class="programlisting">CREATE TABLE image (
    nom             text,
    donnees         oid
);

SELECT lo_creat(-1);       -- renvoie l'OID du nouveau Large Object

SELECT lo_create(43213);   -- tente de créer le Large Object d'OID 43213

SELECT lo_unlink(173454);  -- supprime le Large Object d'OID 173454

INSERT INTO image (nom, donnees)
    VALUES ('superbe image', lo_import('/etc/motd'));

INSERT INTO image (nom, donnees)  -- identique à ci-dessus, mais précise l'OID à utiliser
    VALUES ('superbe image', lo_import('/etc/motd', 68583));

SELECT lo_export(image.donnees, '/tmp/motd') FROM image
    WHERE nom = 'superbe image';
   </pre><p>
  </p><p>
   Les fonctions <code class="function">lo_import</code> et
   <code class="function">lo_export</code> côté serveur se comportent considérablement
   différemment de leurs analogues côté client. Ces deux fonctions lisent et
   écrivent des fichiers dans le système de fichiers du serveur en utilisant
   les droits du propriétaire du serveur de base de données. Du coup, par
   défaut, leur utilisation est restreinte aux superutilisateurs PostgreSQL.
   Au contraire des fonctions côté serveur, les fonctions d'import et
   d'export côté client lisent et écrivent des fichiers dans le système de
   fichiers du client en utilisant les droits du programme client. Les
   fonctions côté client ne nécessitent pas de droits particuliers sur la
   base, sauf celui de lire et écrire le « Large Object » en
   question.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est possible de donner le droit d'utiliser les fonctions serveurs
    <code class="function">lo_import</code> et <code class="function">lo_export</code> à des
    utilisateurs standards avec l'instruction <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>
    mais les implications sur la sécurité doivent être appréhendées avec
    attention. Un utilisateur mal intentionné avec de tels droits pourrait
    facilement les utiliser pour devenir superutilisateur (par exemple en
    réécrivant les fichiers de configuration du serveur) ou pourrait attaquer
    le reste du système de fichiers du serveur, sans avoir à se soucier
    d'obtenir les droits de superutilisateur de la base de données.
    <span class="emphasis"><em>L'accès aux rôles ayant de tels droits doit de ce fait être
    gardé très précautionneusement, tout comme l'accès aux rôles
    superutilisateur.</em></span> Néanmoins, si l'utilisation des fonctions
    serveurs <code class="function">lo_import</code> et <code class="function">lo_export</code>
    sont nécessaires pour certaines tâches de routine, il est plus sûr
    d'utiliser un rôle avec ces droits qu'un rôle avec les droits complets du
    superutilisateur car cela aide à réduire le risque de dommages au niveau
    des erreurs accidentelles.
   </p></div><p>
   Les fonctionnalités de <code class="function">lo_read</code> et
   <code class="function">lo_write</code> sont aussi disponibles via des appels côté
   serveur mais les noms des fonctions diffèrent des interfaces côté client
   du fait qu'elles ne possèdent pas de tiret bas. Vous devez appeler ces
   fonctions avec <code class="function">loread</code> et
   <code class="function">lowrite</code>.
  </p></div></div></body></html>