---
title: "44.4. Données globales avec PL/Tcl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Données globales avec PL/Tcl</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-global.html">18</a> / <a href="../17/pltcl-global.html">17</a> / <strong>16</strong> / <a href="../15/pltcl-global.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-data.html" title="44.3. Valeurs des données avec PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-dbaccess.html" title="44.5. Accès à la base de données depuis PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.3. Valeurs des données avec PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.5. Accès à la base de données depuis PL/Tcl</td></tr></table></div></div>

## 44\.4\. Données globales avec PL/Tcl { id="PLTCL-GLOBAL" }

<div class="pgContent"><a id="id-1.8.9.8.2" class="indexterm"></a><p>
   Quelque fois, il est utile d'avoir des données globales qui sont
   conservées entre deux appels à une fonction ou qui sont partagées entre
   plusieurs fonctions. Ceci peut être facilement obtenu car toutes les
   fonctions PL/Tcl exécutées dans une session partagent le même interpréteur
   Tcl sûr. Donc, toute variable globale Tcl est accessible aux appels de
   fonctions PL/Tcl et persisteront pour la durée de la session SQL (notez
   que les fonctions <span class="application">PL/TclU</span> partagent de la même façon les
   données globales mais elles sont dans un interpréteur Tcl différent et ne
   peuvent pas communiquer avec les fonctions PL/Tcl).
   C'est facile à faire en PL/Tcl mais il existe quelques restrictions qui
   doivent être comprises.
  </p><p>
   Pour des raisons de sécurité, PL/Tcl exécute les fonctions appelées par
   tout rôle SQL dans un interpréteur Tcl séparé pour ce rôle. Ceci empêche
   une interférence accidentelle ou malicieuse d'un utilisateur avec le
   comportement des fonctions PL/Tcl d'un autre utilisateur. Chaque
   interpréteur aura ses propres valeurs pour toutes les variables globales
   Tcl. Du coup, deux fonctions PL/Tcl partageront les mêmes variables
   globales si et seulement si elles sont exécutées par le même rôle SQL.
   Dans une application où une seule session exécute du code sous plusieurs
   rôles SQL(via des fonctions <code class="literal">SECURITY DEFINER</code>, l'utilisation
   de <code class="command">SET ROLE</code>, etc), vous pouvez avoir besoin de mettre des
   étapes explicites pour vous assurer que les fonctions PL/Tcl peuvent
   partager des données. Pour cela, assurez-vous que les fonctions qui doivent
   communiques ont pour propriétaire le même utilisateur et marquez-les avec
   l'option <code class="literal">SECURITY DEFINER</code>. Bien sûr, vous devez faire attention
   à ce que de telles fonctions ne puissent pas être utilisées pour faire
   des choses non souhaitées.
  </p><p>
   Toutes les fonctions PL/TclU utilisées dans une session s'exécutent avec
   le même interpréteur Tcl, qui est bien sûr différent des interpréteurs
   utilisées pour les fonctions PL/Tcl. Donc les données globales sont
   automatiquement partagées entre des fonctions PL/TclU. Ceci n'est pas
   considéré comme un risque de sécurité parce que toutes les fonctions
   PL/TclU s'exécutent dans le même niveau de confiance, celui d'un
   superutilisateur.
  </p><p>
   Pour aider à la protection des fonctions PL/Tcl sur les interférences non
   intentionnelles, un tableau global est rendu disponible pour chaque
   fonction via la commande <code class="function">upvar</code>. Le nom global de cette
   variable est le nom interne de la fonction alors que le nom local est
   <code class="literal">GD</code>. Il est recommandé d'utiliser <code class="literal">GD</code> pour les
   données privées persistantes d'une fonction. Utilisez les variables globales
   Tcl uniquement pour les valeurs que vous avez l'intention de partager avec
   les autres fonctions. (Notez que les tableaux
   <code class="literal">GD</code> sont seulement globaux à l'intérieur d'un interpréteur
   particulier, pour qu'ils ne franchissent pas les restrictions de sécurité
   mentionnées ci-dessus.)
  </p><p>
   Un exemple de l'utilisation de <code class="literal">GD</code> apparaît dans l'exemple
   <code class="function">spi_execp</code> ci-dessous.
  </p></div>
