// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkoauth2_1_0.Models
{
    public class BatchQueryAppPermissionStatusesResponseBody : TeaModel {
        [NameInMap("permissions")]
        [Validation(Required=false)]
        public List<BatchQueryAppPermissionStatusesResponseBodyPermissions> Permissions { get; set; }
        public class BatchQueryAppPermissionStatusesResponseBodyPermissions : TeaModel {
            [NameInMap("code")]
            [Validation(Required=false)]
            public string Code { get; set; }

            [NameInMap("status")]
            [Validation(Required=false)]
            public string Status { get; set; }

        }

    }

}
