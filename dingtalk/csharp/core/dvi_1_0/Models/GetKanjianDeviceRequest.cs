// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkdvi_1_0.Models
{
    public class GetKanjianDeviceRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// 
        /// <b>Example:</b>
        /// <para>BV0000000001</para>
        /// </summary>
        [NameInMap("deviceSn")]
        [Validation(Required=false)]
        public string DeviceSn { get; set; }

    }

}
