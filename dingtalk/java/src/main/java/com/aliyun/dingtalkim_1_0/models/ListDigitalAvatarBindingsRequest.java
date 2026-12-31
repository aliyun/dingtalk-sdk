// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkim_1_0.models;

import com.aliyun.tea.*;

public class ListDigitalAvatarBindingsRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>0</p>
     */
    @NameInMap("cursor")
    public Long cursor;

    /**
     * <strong>example:</strong>
     * <p>100</p>
     */
    @NameInMap("pageSize")
    public Integer pageSize;

    public static ListDigitalAvatarBindingsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListDigitalAvatarBindingsRequest self = new ListDigitalAvatarBindingsRequest();
        return TeaModel.build(map, self);
    }

    public ListDigitalAvatarBindingsRequest setCursor(Long cursor) {
        this.cursor = cursor;
        return this;
    }
    public Long getCursor() {
        return this.cursor;
    }

    public ListDigitalAvatarBindingsRequest setPageSize(Integer pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Integer getPageSize() {
        return this.pageSize;
    }

}
