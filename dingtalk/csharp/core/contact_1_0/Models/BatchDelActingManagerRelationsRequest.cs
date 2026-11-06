// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class BatchDelActingManagerRelationsRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("items")]
        [Validation(Required=false)]
        public List<BatchDelActingManagerRelationsRequestItems> Items { get; set; }
        public class BatchDelActingManagerRelationsRequestItems : TeaModel {
            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("fromStaffId")]
            [Validation(Required=false)]
            public string FromStaffId { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("toStaffId")]
            [Validation(Required=false)]
            public string ToStaffId { get; set; }

        }

    }

}
