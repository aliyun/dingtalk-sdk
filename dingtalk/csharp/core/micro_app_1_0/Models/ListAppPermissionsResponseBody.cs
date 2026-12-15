// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkmicro_app_1_0.Models
{
    public class ListAppPermissionsResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public ListAppPermissionsResponseBodyResult Result { get; set; }
        public class ListAppPermissionsResponseBodyResult : TeaModel {
            [NameInMap("permissions")]
            [Validation(Required=false)]
            public List<ListAppPermissionsResponseBodyResultPermissions> Permissions { get; set; }
            public class ListAppPermissionsResponseBodyResultPermissions : TeaModel {
                /// <summary>
                /// <b>if can be null:</b>
                /// <c>true</c>
                /// </summary>
                [NameInMap("dataScope")]
                [Validation(Required=false)]
                public Dictionary<string, object> DataScope { get; set; }

                [NameInMap("permissionCode")]
                [Validation(Required=false)]
                public string PermissionCode { get; set; }

                [NameInMap("permissionInfo")]
                [Validation(Required=false)]
                public string PermissionInfo { get; set; }

                [NameInMap("permissionType")]
                [Validation(Required=false)]
                public string PermissionType { get; set; }

            }

        }

    }

}
