// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkoauth2_1_0.Models
{
    public class BatchQueryAppPermissionStatusesRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("permissionCodes")]
        [Validation(Required=false)]
        public List<string> PermissionCodes { get; set; }

    }

}
