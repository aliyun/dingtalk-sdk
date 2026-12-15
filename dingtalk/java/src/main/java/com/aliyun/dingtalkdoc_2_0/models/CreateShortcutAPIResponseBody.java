// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdoc_2_0.models;

import com.aliyun.tea.*;

public class CreateShortcutAPIResponseBody extends TeaModel {
    @NameInMap("openDentryInfo")
    public CreateShortcutAPIResponseBodyOpenDentryInfo openDentryInfo;

    public static CreateShortcutAPIResponseBody build(java.util.Map<String, ?> map) throws Exception {
        CreateShortcutAPIResponseBody self = new CreateShortcutAPIResponseBody();
        return TeaModel.build(map, self);
    }

    public CreateShortcutAPIResponseBody setOpenDentryInfo(CreateShortcutAPIResponseBodyOpenDentryInfo openDentryInfo) {
        this.openDentryInfo = openDentryInfo;
        return this;
    }
    public CreateShortcutAPIResponseBodyOpenDentryInfo getOpenDentryInfo() {
        return this.openDentryInfo;
    }

    public static class CreateShortcutAPIResponseBodyOpenDentryInfo extends TeaModel {
        @NameInMap("dentryUuid")
        public String dentryUuid;

        @NameInMap("driveDentryId")
        public String driveDentryId;

        @NameInMap("driveSpaceId")
        public String driveSpaceId;

        @NameInMap("extension")
        public String extension;

        @NameInMap("name")
        public String name;

        @NameInMap("url")
        public String url;

        public static CreateShortcutAPIResponseBodyOpenDentryInfo build(java.util.Map<String, ?> map) throws Exception {
            CreateShortcutAPIResponseBodyOpenDentryInfo self = new CreateShortcutAPIResponseBodyOpenDentryInfo();
            return TeaModel.build(map, self);
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setDentryUuid(String dentryUuid) {
            this.dentryUuid = dentryUuid;
            return this;
        }
        public String getDentryUuid() {
            return this.dentryUuid;
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setDriveDentryId(String driveDentryId) {
            this.driveDentryId = driveDentryId;
            return this;
        }
        public String getDriveDentryId() {
            return this.driveDentryId;
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setDriveSpaceId(String driveSpaceId) {
            this.driveSpaceId = driveSpaceId;
            return this;
        }
        public String getDriveSpaceId() {
            return this.driveSpaceId;
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setExtension(String extension) {
            this.extension = extension;
            return this;
        }
        public String getExtension() {
            return this.extension;
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setName(String name) {
            this.name = name;
            return this;
        }
        public String getName() {
            return this.name;
        }

        public CreateShortcutAPIResponseBodyOpenDentryInfo setUrl(String url) {
            this.url = url;
            return this;
        }
        public String getUrl() {
            return this.url;
        }

    }

}
