// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkmicro_app_1_0.models;

import com.aliyun.tea.*;

public class ListAppPermissionsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("unifiedAppId")
    public String unifiedAppId;

    public static ListAppPermissionsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListAppPermissionsRequest self = new ListAppPermissionsRequest();
        return TeaModel.build(map, self);
    }

    public ListAppPermissionsRequest setUnifiedAppId(String unifiedAppId) {
        this.unifiedAppId = unifiedAppId;
        return this;
    }
    public String getUnifiedAppId() {
        return this.unifiedAppId;
    }

}
