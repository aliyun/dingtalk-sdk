// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkexclusive_1_0.models;

import com.aliyun.tea.*;

public class BatchChangePrivateStorageOpenAppsRequest extends TeaModel {
    @NameInMap("deleteClientIds")
    public java.util.List<String> deleteClientIds;

    @NameInMap("saveClientIds")
    public java.util.List<String> saveClientIds;

    public static BatchChangePrivateStorageOpenAppsRequest build(java.util.Map<String, ?> map) throws Exception {
        BatchChangePrivateStorageOpenAppsRequest self = new BatchChangePrivateStorageOpenAppsRequest();
        return TeaModel.build(map, self);
    }

    public BatchChangePrivateStorageOpenAppsRequest setDeleteClientIds(java.util.List<String> deleteClientIds) {
        this.deleteClientIds = deleteClientIds;
        return this;
    }
    public java.util.List<String> getDeleteClientIds() {
        return this.deleteClientIds;
    }

    public BatchChangePrivateStorageOpenAppsRequest setSaveClientIds(java.util.List<String> saveClientIds) {
        this.saveClientIds = saveClientIds;
        return this;
    }
    public java.util.List<String> getSaveClientIds() {
        return this.saveClientIds;
    }

}
