// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkoauth2_1_0.models;

import com.aliyun.tea.*;

public class BatchQueryAppPermissionStatusesRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("permissionCodes")
    public java.util.List<String> permissionCodes;

    public static BatchQueryAppPermissionStatusesRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchQueryAppPermissionStatusesRequest self = new BatchQueryAppPermissionStatusesRequest();
        return TeaModel.build(map, self);
    }

    public BatchQueryAppPermissionStatusesRequest setPermissionCodes(java.util.List<String> permissionCodes) {
        this.permissionCodes = permissionCodes;
        return this;
    }
    public java.util.List<String> getPermissionCodes() {
        return this.permissionCodes;
    }

}
